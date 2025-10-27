provider "kubernetes" {
  config_path = "~/.kube/config"
}
resource "kubernetes_namespace" "dask" {
  metadata {
    name = "dask"
  }
}
