# Prompt: Painel EMS (app da cliente para iPhone)

Copie tudo abaixo da linha e cole numa conversa nova.

---

Quero criar o **Painel EMS**, um aplicativo de acompanhamento de projetos para as clientes do meu estúdio de design. Eu sou a Emilly Silva (@itsemsdesign) e faço identidade visual, social media e sites. Quero que a cliente tenha um lugar só dela para acompanhar o projeto, mandar materiais e aprovar etapas, sem depender de WhatsApp e e-mail perdidos.

## Formato
- App para iPhone instalável pela tela de início, como PWA: a cliente abre um link no Safari, toca em "Adicionar à Tela de Início" e ele vira um ícone e abre em tela cheia, sem barra do navegador. Não quero publicar na App Store agora.
- Mobile first, pensado para o iPhone (safe areas, notch, Dynamic Island, gestos e toques grandes), mas funcionando também no computador.
- Ícone do app, splash screen e nome "Painel EMS" na tela de início.
- Notificações push no iPhone (iOS 16.4+ com o app instalado), por exemplo "nova etapa pronta pra você aprovar".

## Dois lados
**1. Cliente** (cada uma vê só os próprios projetos)
- Login simples: link mágico por e-mail ou código, sem senha complicada.
- Início: o projeto atual com o nome (ex.: "identidade visual"), em que etapa está e uma barra de progresso.
- Etapas do projeto em linha do tempo, por exemplo: briefing → pesquisa e moodboard → criação → apresentação → ajustes → entrega. Cada etapa tem status (a fazer / em andamento / em aprovação / aprovada) e prazo.
- **Materiais:** a cliente envia logo antiga, fotos, textos e referências (upload de imagem, PDF e link) e vê tudo o que já mandou.
- **Em aprovação:** vê as artes que eu subi, abre em tela cheia, pode **aprovar** ou **pedir ajustes** com comentário (de preferência marcando um ponto na imagem).
- **Entregue:** baixa os arquivos finais organizados (logo em PNG, SVG e PDF, manual da marca etc.).
- **Guia:** o guia de boas-vindas (como eu trabalho, prazos, o que esperar de cada etapa) e um passo a passo de como usar o painel.
- Contrato do projeto disponível para consulta (PDF).

**2. Admin (eu)**
- Cadastro de clientes e projetos, com modelos de etapas por serviço (identidade visual, social media, site).
- Subir artes para aprovação, mover etapas, definir prazos.
- Ver aprovações e pedidos de ajuste num só lugar, com notificação quando a cliente responder.
- Convidar a cliente, que recebe o acesso e o passo a passo.

## Identidade visual (seguir à risca)
- Cores: ivory #fffbde, ivory2 #f4edcb, tinta #2a1433, ameixa #3d1c46, plum #5b216c, violeta #6225d8, violeta2 #7b4df2, lavanda #c0a5c4, lavanda2 #e4d6e6, pink #dd34a8, manteiga #f2cf7a.
- Fontes (Google Fonts): **Anton** para títulos grandes em caixa alta, **Instrument Serif** (com itálico na palavra de destaque, ex.: "identidade *visual*") e **Poppins** para textos e interface.
- Textos em minúsculas e tom próximo e carinhoso ("oi, que bom ter você aqui!").
- Fundo ivory, cartões brancos arredondados, botões violeta com texto ivory, check em círculo pink para itens concluídos, contadores em pílulas lavanda.
- Sombras em tom tinta, nunca preto puro. Detalhes de interface como chips e pílulas e, com moderação, uma estrelinha de retícula como grafismo da marca.

## Técnico (pode sugerir algo melhor se fizer sentido)
- Next.js + Tailwind como PWA (manifest, service worker, ícones Apple), com Supabase para login, banco, armazenamento de arquivos e permissões (cada cliente só acessa os próprios dados), e deploy na Vercel.
- Custo baixo ou zero no começo, porque são poucas clientes.
- Quero conseguir rodar e publicar sem ser programadora: me explique cada passo de forma simples.

## Como quero que você trabalhe
1. Primeiro me mostre a lista de telas e o fluxo da cliente e do admin, e me pergunte o que eu quiser ajustar antes de programar.
2. Depois faça uma versão 1 (MVP) com: login, início do projeto, etapas, envio de materiais, aprovação com comentário, entregues e guia.
3. Deixe para depois: pagamentos, chat em tempo real, app na App Store.
4. No fim, me dê o passo a passo para publicar e para a cliente instalar no iPhone.
