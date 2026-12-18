# Avisos com o app fechado

> **Instalado em 18/12/2026** no projeto `hapyzjfhbobtaellaejv`: tabelas, função `intentio-avisos` e agendador a cada minuto. As chaves ficam na tabela privada `intentio_config`. O passo a passo abaixo só serve para reinstalar.

O Intentio já está pronto no aparelho. Falta instalar, uma vez, a função que dispara os avisos na sua nuvem (Supabase). Leva uns 10 minutos.

Enquanto a função não existir, o painel em **Ajustes › Avisos** mostra "A função de avisos ainda não está instalada" e nada é tentado.

## O que precisa

- A conta do Supabase do projeto `hapyzjfhbobtaellaejv` (a mesma da nuvem do app).
- O Supabase CLI no computador: `npm i -g supabase` (ou `brew install supabase/tap/supabase`).

## Passo a passo

1. **Entrar e ligar o projeto**
   ```
   supabase login
   supabase link --project-ref hapyzjfhbobtaellaejv
   ```

2. **Criar as tabelas**
   ```
   supabase db push
   ```
   (Ou cole o conteúdo de `supabase/migrations/20261217_intentio_avisos.sql` em SQL Editor › New query › Run.)

3. **Gerar as chaves dos avisos** (ficam só na sua nuvem)
   ```
   npx web-push generate-vapid-keys
   ```
   Guarde a *Public Key* e a *Private Key* que aparecerem.

4. **Guardar os segredos e publicar a função**
   ```
   supabase secrets set VAPID_PUBLIC="cole a Public Key" VAPID_PRIVATE="cole a Private Key" VAPID_SUBJECT="mailto:seu-email" CRON_SECRET="invente uma frase longa"
   supabase functions deploy intentio-avisos --no-verify-jwt
   ```
   O `--no-verify-jwt` é porque o agendador chama a função sem conta; a própria função confere a conta do usuário e o segredo do agendador.

5. **Ligar o agendador (a cada minuto)** — no SQL Editor, troque `SEU_SEGREDO` pela frase do CRON_SECRET e rode:
   ```sql
   create extension if not exists pg_cron;
   create extension if not exists pg_net;
   select cron.schedule('intentio-avisos', '* * * * *', $$
     select net.http_post(
       url := 'https://hapyzjfhbobtaellaejv.supabase.co/functions/v1/intentio-avisos',
       headers := '{"Content-Type":"application/json","x-intentio-cron":"SEU_SEGREDO"}'::jsonb,
       body := '{"acao":"disparar"}'::jsonb
     );
   $$);
   select cron.schedule('intentio-limpa', '0 4 * * *', 'select public.intentio_limpa()');
   ```

6. **No app**: Ajustes › Avisos › Com o app fechado › **Verificar** e depois **Ligar**. Aceite a permissão de notificação.

## Onde funciona

- **iPhone e iPad**: só com o Intentio instalado na Tela de Início (Safari › Compartilhar › Adicionar à Tela de Início) e aberto por lá. iOS 16.4 ou mais novo.
- **Android**: Chrome, de preferência com o app instalado.
- **Computador**: Chrome, Edge, Firefox ou Safari.

## O que é avisado

| Aviso | Quando |
|---|---|
| Fim da sessão e da pausa | Na hora em que o tempo acaba |
| Revisões do dia | 19 h, se houver revisão aberta naquele dia |
| Prazos do edital | 9 h, três dias antes, na véspera e no dia (datas do Caminho e da prova) |
| Mínimo do dia | 21 h, se ainda não houve estudo hoje neste aparelho |

O app manda a agenda dos próximos 7 dias sempre que muda algo e quando você sai dele. Cada aparelho ligado recebe os avisos da conta.

## Desligar

Ajustes › Avisos › Desligar (apaga a inscrição deste aparelho). Para parar tudo: `select cron.unschedule('intentio-avisos');`.
