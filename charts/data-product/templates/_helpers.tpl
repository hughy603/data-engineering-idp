{{/*
Expand the name of the chart.
*/}}
{{- define "data-product.name" -}}
{{- default .Chart.Name .Values.nameOverride | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/*
Create a default fully qualified app name.
We truncate at 63 chars because some Kubernetes name fields are limited to this (by the DNS naming spec).
If .Values.name is provided, use it. Otherwise default to .Release.Name
*/}}
{{- define "data-product.fullname" -}}
{{- if .Values.name }}
{{- .Values.name | trunc 63 | trimSuffix "-" }}
{{- else }}
{{- .Release.Name | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- end }}

{{/*
Infers the python package name from the fullname (replacing hyphens with underscores)
unless explicitly overridden.
*/}}
{{- define "data-product.pythonPackage" -}}
{{- if .Values.packageName }}
{{- .Values.packageName }}
{{- else }}
{{- include "data-product.fullname" . | replace "-" "_" }}
{{- end }}
{{- end }}

{{/*
Infers the image repository from the fullname unless overridden.
*/}}
{{- define "data-product.imageRepository" -}}
{{- if .Values.image.repository }}
{{- .Values.image.repository }}
{{- else }}
{{- include "data-product.fullname" . }}
{{- end }}
{{- end }}
