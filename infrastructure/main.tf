# main.tf: Root module that orchestrates the deployment of all child modules.
provider "azurerm" {
  features {}
}
resource "azurerm_resource_group" "rg" {
  name     = "${var.prefix}-rg"
  location = var.location
}
module "networking" {
  source                      = "./modules/networking"
  prefix                      = var.prefix
  location                    = azurerm_resource_group.rg.location
  resource_group_name         = azurerm_resource_group.rg.name
  vnet_address_space          = ["10.1.0.0/16"]
  aks_subnet_address_prefixes = ["10.1.1.0/24"]
}
module "security" {
  source              = "./modules/security"
  prefix              = var.prefix
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
}
module "aks" {
  source                = "./modules/aks"
  prefix                = var.prefix
  location              = azurerm_resource_group.rg.location
  resource_group_name   = azurerm_resource_group.rg.name
  aks_subnet_id         = module.networking.aks_subnet_id
  ssh_public_key        = file(var.ssh_public_key_path)
  node_pools            = var.aks_node_pools
  key_vault_id          = module.security.key_vault_id
  depends_on = [module.networking, module.security]
}