{{/*
Expand the name of the chart.
*/}}
{{- define "orion-metrics.name" -}}
{{- default .Chart.Name .Values.nameOverride | trunc 63 | trimSuffix "-" }}
{{- end -}}