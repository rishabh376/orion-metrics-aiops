# ai_code_reviewer.py - An AI agent that reviews code changes in a pull request.

import os
import sys
import requests
import logging
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# --- Configuration & Setup ---

# Configure logging to provide visibility into the script's execution.
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def get_env_variable(var_name: str) -> str:
    """Gets an environment variable or exits if it's not found."""
    value = os.environ.get(var_name)
    if not value:
        logging.error(f"FATAL: Environment variable '{var_name}' is not set.")
        sys.exit(1) # Exit with an error code to fail the CI/CD job.
    return value

# Get all required information from environment variables passed by the CI/CD system.
# This decouples the script from the CI/CD platform (e.g., GitHub Actions, Azure DevOps).
GITHUB_TOKEN = get_env_variable("GITHUB_TOKEN")
GROQ_API_KEY = get_env_variable("GROQ_API_KEY")
REPO_SLUG = get_env_variable("REPO_SLUG") # Format: "owner/repository"
PR_NUMBER = get_env_variable("PR_NUMBER")

# The code diff is passed as a command-line argument to the script.
if len(sys.argv) < 2:
    logging.error("FATAL: No diff content provided as a command-line argument.")
    sys.exit(1)
pr_diff = sys.argv[1]

# --- AI Agent (LLM Chain) Definition ---

def create_review_agent():
    """Initializes the LangChain agent for code review."""
    logging.info("Initializing AI Code Review Agent...")
    
    # Initialize the LLM. Using LLaMA3 via Groq for high-speed, high-quality generation.
    # temperature=0.1 makes the model more deterministic and factual.
    llm = ChatGroq(temperature=0.1, groq_api_key=GROQ_API_KEY, model_name="llama3-70b-8192")

    # This is the "System Prompt". It defines the AI's persona, context, goal, and constraints.
    # It's the most important part for guiding the AI's behavior.
    system_prompt = """
    You are an expert Senior Software Engineer and a meticulous code reviewer, specializing in Python, Docker, Kubernetes, and Terraform.
    You are reviewing a pull request based on a provided 'git diff'.

    Your instructions are:
    1.  **Analyze the diff:** Carefully examine the code changes for potential bugs, security vulnerabilities (like hardcoded secrets), performance issues, or deviations from best practices.
    2.  **Be concise and constructive:** Provide clear, actionable feedback. If you suggest a change, explain *why* it's better.
    3.  **Use Markdown:** Format your review using Markdown for readability. Use code snippets (` ``` `) where appropriate.
    4.  **Positive Reinforcement:** If the code quality is high, mention what is done well.
    5.  **The Final Verdict:** If there are no significant issues, end your review with "Overall, LGTM! :+1:" (Looks Good To Me!). If there are critical issues, state them clearly.
    6.  **Stay Focused:** Only comment on the code provided in the diff. Do not hallucinate or make up issues.
    """

    # The "Human Prompt" is the template for the actual data we will pass in for each run.
    human_prompt = "Please review the following code changes from a pull request:\n\n```diff\n{diff_content}\n```"
    
    # Create the full prompt template from the system and human messages.
    prompt = ChatPromptTemplate.from_messages([("system", system_prompt), ("human", human_prompt)])
    
    # Create the LangChain "chain" by piping the prompt to the LLM and then to an output parser.
    # The StrOutputParser simply ensures the final output is a clean string.
    chain = prompt | llm | StrOutputParser()
    
    logging.info("AI Agent initialized successfully.")
    return chain

# --- GitHub API Interaction ---

def post_review_comment(comment: str):
    """Posts the AI-generated review as a comment on the GitHub Pull Request."""
    # The GitHub API endpoint for posting comments on an issue/PR.
    comment_url = f"https://api.github.com/repos/{REPO_SLUG}/issues/{PR_NUMBER}/comments"
    
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github.v3+json",
    }
    
    # The payload for the API request.
    body = {"body": f"### 🤖 AI Code Review\n\n{comment}"}
    
    logging.info(f"Posting review to {comment_url}...")
    
    response = requests.post(comment_url, json=body, headers=headers)
    
    if response.status_code == 201:
        logging.info("Successfully posted AI code review comment.")
    else:
        # If the API call fails, log the error and exit to fail the CI/CD job.
        logging.error(f"Failed to post comment: {response.status_code} - {response.text}")
        sys.exit(1)

# --- Main Execution Block ---

if __name__ == "__main__":
    # Check if the diff is empty or too small to be meaningful.
    if len(pr_diff.strip()) < 10:
        logging.info("Diff is empty or too small. Skipping review.")
        sys.exit(0) # Exit successfully.
        
    # Step 1: Create the AI agent.
    reviewer_agent = create_review_agent()
    
    # Step 2: Invoke the agent with the diff content to get the review.
    logging.info("Invoking AI agent to generate code review...")
    review_content = reviewer_agent.invoke({"diff_content": pr_diff})
    logging.info("AI agent finished generating the review.")
    
    # Step 3: Post the generated review to the GitHub PR.
    post_review_comment(review_content)