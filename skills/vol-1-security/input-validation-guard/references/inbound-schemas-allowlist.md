# Blindagem Inbound: Schemas Estritos e Anti-Mass Assignment

## Regras de Ouro

1. **Allowlist Explícita**: declare exatamente os campos aceitos na entrada (DTO dedicado ou schema de runtime). Nunca aceite entidades de banco/ORM diretamente no controller.
2. **Proibido Repassar Objetos Crus**: extraia campo a campo do objeto validado ao persistir (`name: parsed.name, bio: parsed.bio`), nunca `...body` ou `data: req.body`.
3. **Rejeitar ou Descartar Campos Desconhecidos**: use modo estrito (`strict()` no Zod, `extra="forbid"` no Pydantic, `FAIL_ON_UNKNOWN_PROPERTIES` no Jackson) em rotas sensíveis para impedir injeção de campos privilegiados (`role`, `isAdmin`, `saldo`, `planId`).
4. **Restrições de Domínio**: valide comprimento máximo de strings (`max`), faixas numéricas (`min`/`max`, proibindo negativos em quantidades/preços), formatos (`email`, `uuid`, `url`) e enums fechados.

## Exemplos Multi-Stack

### TypeScript (Zod)
```typescript
const UpdateProfileSchema = z.object({
  name: z.string().trim().min(2).max(100),
  bio: z.string().trim().max(300).optional(),
}).strict();

const parsed = UpdateProfileSchema.safeParse(await req.json());
if (!parsed.success) {
  return Response.json({ error: 'Dados inválidos', details: parsed.error.flatten() }, { status: 400 });
}

await db.user.update({
  where: { id: userId },
  data: { name: parsed.data.name, bio: parsed.data.bio },
});
```

### Java (Spring + Bean Validation)
```java
public record UpdateProfileRequest(
    @NotBlank @Size(min = 2, max = 100) String name,
    @Size(max = 300) String bio
) {}

// Controller recebe @Valid UpdateProfileRequest e mapeia explicitamente para a entidade
```

### Python (Pydantic v2)
```python
class UpdateProfileRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=2, max_length=100)
    bio: str | None = Field(default=None, max_length=300)
```
