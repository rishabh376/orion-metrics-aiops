variable "prefix" {
  type        = string
  description = "A prefix for all resources, e.g., 'orion-dev'."
}
variable "location" {
  type        = string
  description = "The Azure region for deployment."
  default     = "East US"
}
variable "ssh_public_key_path" {
  type        = string
  description = "Path to the SSH public key file (e.g., './id_rsa.pub')."
}
variable "aks_node_pools" {
  type = map(object({
    name       = string
    vm_size    = string
    node_count = number
    is_default = bool
  }))
  description = "Configuration for AKS node pools."
}