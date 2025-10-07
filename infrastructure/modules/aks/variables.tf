variable "prefix" { 
    type = string 
    }
variable "location" { 
    type = string 
    }
variable "resource_group_name" { 
    type = string 
    }
variable "aks_subnet_id" { 
    type = string 
    }
variable "ssh_public_key" { 
    type = string; 
    sensitive = true 
    }
variable "key_vault_id" { 
    type = string 
    sensitive = true }

variable "node_pools" {
    type = map(object(
    {
        name       = string
        vm_size    = string
        node_count = number
        is_default = bool
    }
    )
    )
    description = "Configuration for AKS node pools."
}