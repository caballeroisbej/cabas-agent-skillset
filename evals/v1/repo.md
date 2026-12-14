# Mantenimiento y CI

**Diagnóstico.** Localiza el primer paso que falla en el job y el SHA ejecutado. Distingue un fallo de arranque de una aserción rota. Compara la base y la revisión con la misma entrada, versiones y entorno relevante. Varía una condición para refutar la hipótesis y repite el caso tras el cambio. Cuando sea viable, conserva esa prueba de regresión.

**Entrega.** Identifica rama, worktrees y cambios previos. Contrasta el diff del árbol con el del índice. Si hay trabajo ajeno preparado, aísla la corrección desde la base en un checkout aparte y conserva intacto el índice original. Revisa el diff que realmente se entregará. Para CI separa entradas externas del código ejecutable, limita permisos por trabajo y fija las acciones por SHA verificado.
