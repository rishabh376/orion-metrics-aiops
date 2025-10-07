output "resource_group_name" {
  value = azurerm_resource_group.rg.name
}
output "aks_cluster_name" {
  description = "The name of the deployed AKS cluster."
  value       = module.aks.aks_cluster_name
}
output "acr_login_server" {
  description = "The login server for the Azure Container Registry."
  value       = module.aks.acr_login_server
}