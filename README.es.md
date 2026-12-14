# Skillset de Caba

[Ejemplos de pedidos](docs/prompt-templates.es.md) · [Historial de cambios](CHANGELOG.md)

[Pruebas locales](CONTRIBUTING.md) · [Seguridad](SECURITY.md) · [Fuentes](skills/skillset-desarrollo/references/fuentes.md)

Una skill de uso explícito para combinar criterio de producto, diseño original y movimiento según cada encargo. No instala hooks, no añade instrucciones globales y no enruta todos los mensajes.

## Uso

En Codex escribe **`$skillset-desarrollo`** o pide «usa el skillset». En Claude Code usa **`/skillset-desarrollo`** o pide explícitamente que use el skillset. Incluye el encargo y cualquier referencia importante.

La skill consulta solo las fuentes útiles para el trabajo: preferencias de Caba, frontend-design de Anthropic, principios de motion-design de LottieFiles y guías oficiales de GSAP. Cuando estén disponibles también puede consultar skills individuales como impeccable, animate, motion y prototype. Las referencias incluidas no se activan solas ni instalan dependencias de los proyectos.

## Instalar o actualizar

```bash
bash install.sh --list
bash install.sh
```

El instalador enlaza la skill de Codex y su entrada compatible con Claude Code desde esta carpeta. Ambas comparten las mismas referencias. Si ya existe otra versión en ese nombre, la preserva en una carpeta de respaldo fuera de las carpetas activas. Retira los bloques de ruteo anteriores del pack si existen y el hook anterior de Claude sin modificar otros hooks. Reinicia los agentes después de instalar.

Para instalar en uno solo: `bash install.sh --agents codex` o `bash install.sh --agents claude-code`. Para desconectar los enlaces creados: `bash uninstall.sh`. No elimina skills individuales existentes.

Las referencias externas están fijadas a commits y su procedencia aparece en `skills/skillset-desarrollo/references/fuentes.md`. Los documentos y manifiestos del pack anterior son históricos y no forman parte del instalador actual. Las reglas de ruteo, el gate y sus pruebas fueron retirados.
