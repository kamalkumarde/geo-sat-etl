output "dask_namespace" {
  value = kubernetes_namespace.dask.metadata[0].name
}
