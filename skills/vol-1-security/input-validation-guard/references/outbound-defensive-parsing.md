# Blindagem Outbound: Parsing Defensivo de APIs Terceiras

Tipos estáticos (`as User`, generics apagados em runtime) **não protegem** contra mudanças silenciosas de APIs externas (campo string virar `null`, API retornar HTML 502 no lugar de JSON, alteração de estrutura aninhada).

## Padrão Adapter / Anti-Corruption Layer

1. **Validar na Borda**: valide o JSON externo imediatamente na função/cliente HTTP antes de propagar para serviços, banco local ou UI.
2. **Converter para Modelo Interno**: nunca exponha o objeto cru da API terceira no resto da aplicação — mapeie para um tipo de domínio interno estável.
3. **Tratar Nulos e Opcionais Explicitamente**: use defaults seguros ou `nullable()`/`Optional` para campos não garantidos pelo provedor.
4. **Sanitizar URLs e Conteúdo Renderizável**: se a API retornar URLs para links/redirecionamentos, valide o protocolo (`https://` — bloqueando `javascript:` e `data:`); nunca injete HTML cru sem sanitização.
5. **Log Técnico + Erro Amigável**: ao falhar o contrato externo, registre erro estruturado (sem vazar segredos/PII) e lance erro de integração tratado.

## Exemplo (TypeScript / Zod)

```typescript
const ExternalAddressSchema = z.object({
  cep: z.string(),
  logradouro: z.string().nullable().transform(v => v ?? ''),
  localidade: z.string(),
  uf: z.string().length(2),
});

export async function fetchAddressByCep(cep: string) {
  const res = await fetch(`https://viacep.com.br/ws/${encodeURIComponent(cep)}/json/`);
  if (!res.ok) throw new Error(`Falha HTTP ${res.status} ao consultar serviço de CEP`);

  const parsed = ExternalAddressSchema.safeParse(await res.json());
  if (!parsed.success) {
    console.error('Contrato inesperado da API de CEP', parsed.error.flatten());
    throw new Error('Não foi possível interpretar o endereço retornado pelo serviço.');
  }
  return parsed.data;
}
```
