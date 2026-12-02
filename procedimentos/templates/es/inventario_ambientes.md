<!--
VDSE · Inventario de ambientes · POP-01 Ambientes
Instrucciones para agentes de código:
- Actualice este inventario en el mismo pull request que crea o modifica un ambiente.
- Nunca registre secretos, contraseñas ni claves en este archivo.
-->

# Inventario de ambientes · [producto] · revisado el [AAAA-MM-DD]

| Ambiente | Finalidad | Responsable | Quién accede | Clase de datos | ¿Creado por código? | Última revisión de acceso |
|---|---|---|---|---|---|---|
| Desarrollo | Construir y probar cambios | | Ingeniería, calidad, agentes en sandbox | Sintéticos o anonimizados | | |
| Staging | Validar la versión candidata | | Calidad, producto, usuarios invitados | Anonimizados | | |
| Producción | Atender a clientes reales | | Operación, acceso mínimo y nominal | Reales y protegidos | | |

## Paridad entre staging y producción
| Ítem | Staging | Producción | ¿Divergencia registrada? |
|---|---|---|---|
| Runtime | | | |
| Configuración | | | |
| Dependencias | | | |

## Recuperación
- RPO: [valor] · RTO: [valor] · Última prueba de restauración: [fecha y resultado]

---
Plantilla del VDSE. © 2026 Fernando “Teco” Sodré · About Digital Inovação em Negócios. Licenciada bajo CC BY-NC 4.0 (uso no comercial): https://creativecommons.org/licenses/by-nc/4.0/deed.es
