# OpenLegi: setup help

Give these steps in French, only the ones the student needs. Each student has their own account.

1. Account: https://www.openlegi.fr/accounts/signup/
2. claude.ai: Paramètres → Connecteurs → connecteur personnalisé, URL `https://mcp.openlegi.fr/legifrance/mcp`. Client ID if asked: the one on https://www.openlegi.fr/documentation/demarrage-rapide/probleme-connexion-claude-oauth/ (secret left empty).
3. Claude Code: copy the service URL (with the personal token) from https://auth.openlegi.fr/users/dashboard/ and run `claude mcp add --transport http openlegi "URL"`. The student runs it; never ask them to paste the URL to you.
4. Only if the student asks about speed or keys (the skill works without): their own free Légifrance key removes the shared usage limit. piste.gouv.fr → application subscribed to the Légifrance API (approval can take days) → Production → copy Client ID and Consumer Secret → OpenLegi dashboard → Clés OAuth → Ajouter une clé → wait for « Active ». Doc: https://www.openlegi.fr/documentation/demarrage-rapide/cles-api-personnelles/

`page_size` is capped at 10 on the shared access, 50 with the student's own key. Codes, judicial and administrative case law answered on a free shared account (tested December 2026); if a tool asks for a subscription or refuses, use the court's own site.
