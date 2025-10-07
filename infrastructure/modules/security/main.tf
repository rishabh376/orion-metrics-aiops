data "azurerm_client_config" "current" {}
resource "azurerm_key_vault" "kv" {
  name                        = "${var.prefix}-kv-${random_string.suffix.result}"
  location                    = var.location
  resource_group_name         = var.resource_group_name
  tenant_id                   = data.azurerm_client_config.current.tenant_id
  sku_name                    = "standard"
  soft_delete_retention_days  = 7
  enabled_for_template_deployment = true # Required for certain integrations
  access_policy {
    tenant_id = data.azurerm_client_config.current.tenant_id
    object_id = data.azurerm_client_config.current.object_id
    secret_permissions = [
      "Get", "List", "Set", "Delete", "Purge"
    ]
  }
}
resource "random_string" "suffix" {
  length  = 6
  special = false
  upper   = false
}