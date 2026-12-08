<!-- This file is auto-generated from services.yaml. Do not edit directly. -->
# SaaS 認証情報・OAuth 連携解除クイックガイド

インシデント発生時や定期棚卸しの際に、SaaS の **OAuth 連携解除・API キー／トークン無効化** の公式手順へ素早く辿り着くためのリンク集です（現在 89 サービス掲載、アルファベット順 → 五十音順）。

* `Cmd + F` / `Ctrl + F` でサービス名を検索してご利用ください。
* 正データは [`services.yaml`](services.yaml) で管理しています（そのまま CSV 化・社内ツール取り込み等にも利用できます）。
* **免責事項**: SaaS の管理画面 UI や仕様は予告なく変更されることがあります。実際の操作前には必ず各サービスの公式ドキュメントおよび業務影響をご確認ください。
* **情報提供・修正歓迎**: 対象 SaaS の追加、リンク切れや仕様変更の修正は Issue / Pull Request でお気軽にご連絡ください。

---

| サービス | サービス URL | OAuth 公式手順 | API 公式手順 |
| --- | --- | --- | --- |
| **Airtable** | https://www.airtable.com/ | [OAuth 連携（英語）](https://support.airtable.com/articles/6811769763-third-party-integrations-via-oauth-overview) | [PAT 管理（英語）](https://support.airtable.com/articles/9934989703-creating-personal-access-tokens) |
| **Amazon Web Services** (AWS IAM) | https://aws.amazon.com/ | - | [IAM ロールの削除](https://docs.aws.amazon.com/ja_jp/IAM/latest/UserGuide/id_roles_manage_delete.html) / [IAM アクセスキー](https://docs.aws.amazon.com/ja_jp/IAM/latest/UserGuide/id_credentials_access-keys.html) |
| **Asana** | https://asana.com/ | [API / 認可解除](https://help.asana.com/s/article/api?language=ja) / [管理者向け連携管理](https://help.asana.com/s/article/app-management-and-integrations?language=ja) | [API / 認可解除](https://help.asana.com/s/article/api?language=ja) |
| **Atlassian** | https://www.atlassian.com/ | - | [管理 API キー（組織・一部英語）](https://support.atlassian.com/ja/organization-administration/docs/manage-an-organization-with-the-admin-apis/) |
| **Auth0** | https://auth0.com/ | [トークン取り消し（英語）](https://auth0.com/docs/secure/tokens/refresh-tokens/revoke-refresh-tokens) | [Client Secret ローテーション（英語）](https://auth0.com/docs/get-started/applications/rotate-client-secret) |
| **AWS IAM Identity Center** | https://aws.amazon.com/jp/iam/identity-center/ | - | [IAM ロールの削除](https://docs.aws.amazon.com/ja_jp/IAM/latest/UserGuide/id_roles_manage_delete.html) |
| **Backlog** | https://backlog.com/ | [OAuth アプリ連携解除（Nulab）](https://support-ja.nulab.com/hc/ja/articles/115001055548-%E3%82%A2%E3%83%97%E3%83%AA%E3%82%B1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AE%E7%AE%A1%E7%90%86) | [公式ヘルプ](https://support-ja.backlog.com/hc/ja/articles/360035641754-API%E3%81%AE%E8%A8%AD%E5%AE%9A) |
| **Bitbucket** (Bitbucket Cloud) | https://bitbucket.org/ | [OAuth 認可（一部英語）](https://support.atlassian.com/ja/bitbucket-cloud/kb/revoke-app-authorization-from-a-bitbucket-account/) | [API トークン](https://support.atlassian.com/ja/bitbucket-cloud/docs/revoke-an-api-token/) / [ワークスペース用](https://support.atlassian.com/ja/bitbucket-cloud/docs/revoke-a-workspace-access-token/) |
| **Bitwarden** | https://bitwarden.com/ | - | [API キーのローテーション](https://bitwarden.com/ja-jp/help/personal-api-key/) / [Bitwarden 公開 API](https://bitwarden.com/ja-jp/help/public-api/) |
| **Box** | https://www.box.com/ | [統合アプリ設定](https://docs.box.com/ja/box-admin-tools/how-to-guides-for-admins/application-settings-for-your-enterprise) | [Platform アプリ管理](https://docs.box.com/ja/box-admin-tools/how-to-guides-for-admins/managing-platform-apps) |
| **Calendly** | https://calendly.com/ | [OAuth 取り消し（英語）](https://developer.calendly.com/api-docs/calendly-o-auth/o-auth/post-oauth-revoke) | [PAT 管理（英語）](https://developer.calendly.com/docs/authentication/how-to-authenticate-with-personal-access-tokens) |
| **Chatwork** | https://go.chatwork.com/ja/ | [OAuth クライアント](https://help.chatwork.com/hc/ja/articles/115000169521-OAuth%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88%E3%82%92%E8%A8%AD%E5%AE%9A%E3%81%99%E3%82%8B) | [API トークン](https://help.chatwork.com/hc/ja/articles/115000172402-API%E3%83%88%E3%83%BC%E3%82%AF%E3%83%B3%E3%82%92%E7%99%BA%E8%A1%8C%E3%81%99%E3%82%8B) |
| **Claude コンソール** (Anthropic) | https://www.anthropic.com/ | - | [Admin API キー管理](https://platform.claude.com/docs/ja/manage-claude/admin-api-keys) / [開発者 API キー](https://platform.claude.com/docs/ja/manage-claude/api-keys) |
| **Cloudflare** | https://www.cloudflare.com/ | - | [Roll tokens（英語）](https://developers.cloudflare.com/fundamentals/api/how-to/roll-token/) |
| **CloudGate UNO** | https://www.cloudgate.jp/ | - | [API クライアント](https://cg-support.isr.co.jp/hc/ja/articles/900001138486-API%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9%E7%94%BB%E9%9D%A2-API%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88%E3%82%BF%E3%83%96) / [SP 削除](https://cg-support.isr.co.jp/hc/ja/articles/8422999722265-%E3%82%B5%E3%83%BC%E3%83%93%E3%82%B9%E3%83%97%E3%83%AD%E3%83%90%E3%82%A4%E3%83%80%E3%83%BC%E3%82%92%E5%89%8A%E9%99%A4%E3%81%99%E3%82%8B) |
| **Confluence** | https://www.atlassian.com/ja/software/confluence | [サードパーティアプリ管理（一部英語）](https://support.atlassian.com/ja/security-and-access-policies/docs/manage-your-users-third-party-apps/) | - |
| **cybozu.com 共通管理** | https://www.cybozu.com/jp/ | [外部連携解除](https://jp.kintone.help/general/ja/user/list_personal/cooperation) | [共通管理 API トークン](https://jp.kintone.help/general/ja/admin/list_externalservices/api_token) |
| **Datadog** | https://www.datadoghq.com/ | - | [API / アプリケーションキー](https://docs.datadoghq.com/ja/account_management/api-app-keys/) |
| **DirectCloud** | https://directcloud.jp/ | - | [API キー管理](https://help.directcloud.jp/s/article/operation-of-administrator-function11164) |
| **Discord** | https://discord.com/ | [アプリ削除・認証解除](https://support-apps.discord.com/hc/ja/articles/26577510840087-%E3%82%A2%E3%83%97%E3%83%AA%E3%81%A8%E3%81%AF) / [サーバー連携管理](https://support.discord.com/hc/ja/articles/360045093012-%E3%82%B5%E3%83%BC%E3%83%90%E3%83%BC%E9%80%A3%E6%90%BA%E3%82%B5%E3%83%BC%E3%83%93%E3%82%B9%E3%83%9A%E3%83%BC%E3%82%B8) | [Bot トークン（英語）](https://support-dev.discord.com/hc/en-us/articles/6470840524311-Why-can-t-I-copy-my-bot-s-token) |
| **DocBase** | https://docbase.io/ | - | [セキュリティパック](https://help.docbase.io/posts/250561) / [API ドキュメント](https://help.docbase.io/posts/45703) |
| **DocuSign** | https://www.docusign.com/ | [同意取り消し（英語）](https://developers.docusign.com/platform/auth/consent/) | [アプリとキー](https://support.docusign.com/s/document-item?language=ja&bundleId=pik1583277475390&topicId=pmp1583277397015.html&_LANG=jajp) |
| **Dropbox Business** | https://www.dropbox.com/ | [チームアプリ管理](https://help.dropbox.com/ja-jp/integrations/app-integrations) / [個人リンク解除](https://help.dropbox.com/ja-jp/integrations/third-party-apps) | - |
| **esa** | https://esa.io/ | [API アクセス設定](https://docs.esa.io/posts/556) | [API アクセス設定](https://docs.esa.io/posts/556) / [アクセスリクエスト](https://docs.esa.io/posts/558) |
| **freeeサイン** | https://www.freee.co.jp/sign/ | [OAuth クライアント](https://support.freee.co.jp/hc/ja/articles/7119702256537-OAuth2-0API%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88%E3%82%92%E8%A8%AD%E5%AE%9A%E3%81%99%E3%82%8B) / [API 仕様](https://ninja-sign.com/v1/docs#/) | [認証版 API ガイド](https://support.freee.co.jp/hc/ja/articles/7509424637721-freee%E3%82%B5%E3%82%A4%E3%83%B3%E8%AA%8D%E8%A8%BC%E7%89%88API-%E5%88%A9%E7%94%A8%E3%82%AC%E3%82%A4%E3%83%89) |
| **freee人事労務** | https://www.freee.co.jp/hr/ | [公式ヘルプ](https://support.freee.co.jp/hc/ja/articles/360028792712-freee%E3%82%A2%E3%83%97%E3%83%AA%E3%82%B9%E3%83%88%E3%82%A2%E3%81%AE%E4%BD%BF%E3%81%84%E6%96%B9) | - |
| **freee会計** | https://www.freee.co.jp/accounting/ | [公式ヘルプ](https://support.freee.co.jp/hc/ja/articles/360028792712-freee%E3%82%A2%E3%83%97%E3%83%AA%E3%82%B9%E3%83%88%E3%82%A2%E3%81%AE%E4%BD%BF%E3%81%84%E6%96%B9) | - |
| **GitHub** | https://github.com/ | [OAuth アプリの拒否](https://docs.github.com/ja/organizations/managing-oauth-access-to-your-organizations-data/denying-access-to-a-previously-approved-oauth-app-for-your-organization) / [GitHub App の確認・削除](https://docs.github.com/ja/apps/using-github-apps/reviewing-and-modifying-installed-github-apps) | [PAT の取り消し](https://docs.github.com/ja/organizations/managing-programmatic-access-to-your-organization/reviewing-and-revoking-personal-access-tokens-in-your-organization) |
| **GitLab** | https://about.gitlab.com/ | [OAuth 連携](https://docs.gitlab.com/ja-jp/integration/oauth_provider/) | [PAT](https://docs.gitlab.com/ja-jp/user/profile/personal_access_tokens/) / [グループトークン](https://docs.gitlab.com/ja-jp/user/group/settings/group_access_tokens/) |
| **GMOトラスト・ログイン** | https://trustlogin.com/ | - | [公式サポート](https://support.trustlogin.com/hc/ja) |
| **Google Cloud** | https://cloud.google.com/ | [OAuth クライアント管理（英語）](https://support.google.com/cloud/answer/15549257?hl=ja) / [Google アカウント外部アプリ解除](https://support.google.com/accounts/answer/13533235?hl=ja) | [サービスアカウントキー削除](https://docs.cloud.google.com/iam/docs/keys-create-delete?hl=ja) |
| **Google Workspace** | https://workspace.google.com/ | [公式ヘルプ](https://support.google.com/a/answer/7281227?hl=ja) | - |
| **HENNGE One** | https://hennge.com/jp/service/one/ | - | [API 機能の利用方法](https://support.hdeone.com/hc/ja/articles/43325331847065--Access-Control-API-%E6%A9%9F%E8%83%BD%E3%81%AE%E5%88%A9%E7%94%A8%E6%96%B9%E6%B3%95) |
| **Heroku** | https://www.heroku.com/ | [OAuth](https://devcenter.heroku.com/ja/articles/oauth) | [API 認証](https://devcenter.heroku.com/ja/articles/authentication) |
| **HubSpot** | https://www.hubspot.jp/ | [公式ヘルプ](https://knowledge.hubspot.com/ja/integrations/manage-your-connected-apps) | - |
| **Jira** | https://www.atlassian.com/ja/software/jira | - | [ユーザー API トークンの取り消し](https://support.atlassian.com/ja/security-and-access-policies/docs/revoke-user-api-tokens/) / [管理 API キー（組織・一部英語）](https://support.atlassian.com/ja/organization-administration/docs/manage-an-organization-with-the-admin-apis/) |
| **Kandji** (Iru) | https://www.kandji.io/ | - | [Kandji API（英語）](https://support.kandji.io/kb/kandji-api) |
| **Keeper** | https://www.keepersecurity.com/ | - | [SCIM プロビジョニング](https://docs.keeper.io/enterprise-guide/jp/user-and-team-provisioning/automated-provisioning-with-scim) |
| **Kibela** | https://kibe.la/ | [連携済みアプリ](https://support.kibe.la/ja-jp/%E9%80%A3%E6%90%BA%E6%B8%88%E3%81%BF%E3%82%A2%E3%83%97%E3%83%AA%E3%82%B1-%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AE%E7%AE%A1%E7%90%86%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6) | [アクセストークン](https://support.kibe.la/ja-jp/api%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9%E3%83%88-%E3%82%AF%E3%83%B3%E3%81%AE%E5%8F%96%E5%BE%97%E6%96%B9%E6%B3%95%E3%82%92%E6%95%99%E3%81%88%E3%81%A6%E3%81%8F%E3%81%A0%E3%81%95%E3%81%84-) |
| **KING OF TIME** | https://www.kingoftime.jp/ | [WebAPI 連携設定（一覧・削除）](https://support.ta.kingoftime.jp/hc/ja/articles/360038857633-API%E9%80%A3%E6%90%BA%E3%82%B5%E3%83%BC%E3%83%93%E3%82%B9%E4%BB%A5%E5%A4%96%E3%81%AB-%E7%9B%B4%E6%8E%A5WebAPI%E3%82%92%E5%88%A9%E7%94%A8%E3%81%99%E3%82%8B%E6%96%B9%E6%B3%95) / [既存アクセストークン確認](https://support.ta.kingoftime.jp/hc/ja/articles/38722698055321--WebAPI-%E6%97%A2%E5%AD%98%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9%E3%83%88%E3%83%BC%E3%82%AF%E3%83%B3%E3%81%AE%E7%A2%BA%E8%AA%8D%E6%96%B9%E6%B3%95) | [WebAPI 利用ガイド](https://support.ta.kingoftime.jp/hc/ja/articles/360038857633-API%E9%80%A3%E6%90%BA%E3%82%B5%E3%83%BC%E3%83%93%E3%82%B9%E4%BB%A5%E5%A4%96%E3%81%AB-%E7%9B%B4%E6%8E%A5WebAPI%E3%82%92%E5%88%A9%E7%94%A8%E3%81%99%E3%82%8B%E6%96%B9%E6%B3%95) / [既存アクセストークン確認](https://support.ta.kingoftime.jp/hc/ja/articles/38722698055321--WebAPI-%E6%97%A2%E5%AD%98%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9%E3%83%88%E3%83%BC%E3%82%AF%E3%83%B3%E3%81%AE%E7%A2%BA%E8%AA%8D%E6%96%B9%E6%B3%95) |
| **kintone（グローバル版）** | https://www.kintone.com/ | - | [共通管理 API トークン（英語）](https://us.kintone.help/general/en/admin/list_externalservices/api_token) / [アプリ API トークン（英語）](https://us.kintone.help/k/en/app/api/api_token) |
| **kintone（日本版）** | https://kintone.cybozu.co.jp/ | - | [kintone API トークン](https://jp.kintone.help/k/ja/app/api/api_token) / [共通管理 API トークン](https://jp.kintone.help/general/ja/admin/list_externalservices/api_token) |
| **LANSCOPE エンドポイントマネージャー（デバイス）** | https://www.lanscope.jp/endpoint-manager/ | - | [サポート案内（要ログイン）](https://www.lanscope.jp/endpoint-manager/support/user/) |
| **Lark** | https://www.larksuite.com/ | [アプリ削除・無効化（管理者）](https://www.larksuite.com/hc/ja-JP/articles/284874730500-%E7%AE%A1%E7%90%86%E8%80%85-%E3%83%AF%E3%83%BC%E3%82%AF%E3%83%97%E3%83%AC%E3%82%A4%E3%82%B9%E3%81%8B%E3%82%89%E3%82%A2%E3%83%97%E3%83%AA%E3%82%92%E5%89%8A%E9%99%A4%E3%83%BB%E7%84%A1%E5%8A%B9%E5%8C%96%E3%81%99%E3%82%8B) / [アプリ権限の取り消し](https://www.larksuite.com/hc/ja-JP/articles/658373829199-%E3%82%A2%E3%83%97%E3%83%AA%E6%A8%A9%E9%99%90%E3%82%92%E7%AE%A1%E7%90%86%E3%81%99%E3%82%8B) | [App Secret リセット（英語）](https://open.larksuite.com/document/server-docs/getting-started/terminology) |
| **LastPass** | https://www.lastpass.com/ | - | [Enterprise API（英語）](https://support.lastpass.com/s/document-item?bundleId=lastpass&topicId=LastPass%2Fenterprise_api_reset_provisioning_hash.html&_LANG=enus) |
| **LINE WORKS** | https://line-works.com/ | [認可・認証](https://developers.worksmobile.com/jp/docs/auth) | [SCIM 長期トークン](https://developers.worksmobile.com/jp/docs/scim-long-lived-token) |
| **Linear** | https://linear.app/ | [Security & Access（英語）](https://linear.app/docs/security-and-access) | [API & Webhooks（英語）](https://linear.app/docs/api-and-webhooks) |
| **Lucidchart** | https://www.lucidchart.com/ | [外部アプリ切断](https://help.lucid.co/hc/ja/articles/44825547138836-Lucid-%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E3%81%AB%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9%E3%81%A7%E3%81%8D%E3%82%8B%E5%A4%96%E9%83%A8%E3%82%A2%E3%83%97%E3%83%AA%E3%81%A8-Web-%E3%82%B5%E3%82%A4%E3%83%88%E3%82%92%E8%A1%A8%E7%A4%BA%E3%81%8A%E3%82%88%E3%81%B3%E7%AE%A1%E7%90%86%E3%81%99%E3%82%8B) / [OAuth 2.0 Client Secret リセット（英語）](https://developer.lucid.co/docs/oauth-20-client-creation) | [開発者ツール / SCIM](https://help.lucid.co/hc/ja/articles/17919029366164-Lucid-%E3%81%AE%E9%96%8B%E7%99%BA%E8%80%85%E3%83%84%E3%83%BC%E3%83%AB) |
| **Microsoft 365** | https://www.microsoft.com/ja-jp/microsoft-365 | [アプリ削除](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/delete-application-portal) / [アクセス許可の確認・取り消し](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/manage-application-permissions) | - |
| **Microsoft Entra ID** (Azure AD) | https://www.microsoft.com/ja-jp/security/business/identity-access/microsoft-entra-id | [アプリ削除](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/delete-application-portal) / [アクセス許可の確認・取り消し](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/manage-application-permissions) | - |
| **Miro** | https://miro.com/ | [アプリ削除](https://help.miro.com/hc/ja/articles/360017731093-%E3%82%A2%E3%83%97%E3%83%AA%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E6%96%B9%E6%B3%95) / [アプリ管理](https://help.miro.com/hc/ja/articles/4404659741458-%E3%82%A2%E3%83%97%E3%83%AA%E7%AE%A1%E7%90%86) | - |
| **Netlify** | https://www.netlify.com/ | [OAuth アプリ取り消し（英語）](https://docs.netlify.com/manage/accounts-and-billing/user-settings/) | [PAT 管理（英語）](https://docs.netlify.com/manage/accounts-and-billing/user-settings/) |
| **Netskope** | https://www.netskope.com/ | - | [RBAC / トークン管理（英語）](https://docs.netskope.com/en/administrators-rbac-v3#create-a-new-service-account) / [REST API v2（英語）](https://docs.netskope.com/en/rest-api-v2-overview-312207) |
| **New Relic** | https://newrelic.com/ | - | [New Relic API キー](https://docs.newrelic.com/jp/docs/apis/intro-apis/new-relic-api-keys/) |
| **NotePM** | https://notepm.jp/ | - | [API 機能の無効化](https://help.notepm.jp/hc/ja/articles/17261014906521-%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9%E3%83%88%E3%83%BC%E3%82%AF%E3%83%B3%E3%81%AE%E7%99%BA%E8%A1%8C-API%E6%A9%9F%E8%83%BD-%E3%82%92%E7%84%A1%E5%8A%B9%E3%81%AB%E3%81%99%E3%82%8B) / [API ドキュメント](https://notepm.jp/docs/api) |
| **Notion** | https://www.notion.com/ | [公式ヘルプ](https://www.notion.com/ja/help/add-and-manage-connections-with-the-api) | [公式ヘルプ](https://www.notion.com/ja/help/add-and-manage-connections-with-the-api) |
| **Okta** | https://www.okta.com/ | - | [API トークン管理](https://help.okta.com/oie/ja-jp/content/topics/security/api.htm) |
| **OneLogin** | https://www.onelogin.com/ | - | [API Credentials（英語）](https://developers.onelogin.com/api-docs/2/getting-started/working-with-api-credentials/) |
| **OpenAI Platform** | https://openai.com/api/ | - | [Admin API キー（Platform）](https://help.openai.com/ja-jp/articles/9687866-admin-and-audit-logs-api-for-the-api-platform) / [管理者キー（Admin Console）](https://help.openai.com/ja-jp/articles/20001407-managing-admin-keys-in-admin-console) / [API キー管理](https://help.openai.com/ja-jp/articles/4936850-where-do-i-find-my-openai-api-key) |
| **OpenAI Platform** (Project level) | https://openai.com/api/ | - | [API キー管理](https://help.openai.com/ja-jp/articles/4936850-where-do-i-find-my-openai-api-key) |
| **PagerDuty** | https://www.pagerduty.com/ | [Scoped OAuth Apps 管理（英語）](https://docs.pagerduty.com/integrations/apps/scoped-oauth-apps) / [Linked Accounts 解除（英語）](https://docs.pagerduty.com/account-admin/user-profile/user-settings) | [API Access Keys（英語）](https://docs.pagerduty.com/account-admin/api-access-keys) |
| **Salesforce** | https://www.salesforce.com/ | [OAuth セッション管理](https://help.salesforce.com/s/articleView?language=ja&id=xcloud.connected_app_manage_current_sessions.htm&type=5) | - |
| **Sansan** | https://jp.sansan.com/ | - | [API 連携ガイド](https://jp-help.sansan.com/hc/ja/articles/206511517-API%E3%82%92%E5%88%A9%E7%94%A8%E3%81%97%E3%81%A6%E4%BB%96%E3%82%B7%E3%82%B9%E3%83%86%E3%83%A0%E3%81%A8%E9%80%A3%E6%90%BA%E3%81%99%E3%82%8B) / [ユーザー一時停止](https://jp-help.sansan.com/hc/ja/articles/15640494829337-%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%82%92%E4%B8%80%E6%99%82%E5%81%9C%E6%AD%A2%E3%81%99%E3%82%8B) |
| **SendGrid** | https://sendgrid.com/ | - | [API Keys（日本語）](https://sendgrid.kke.co.jp/docs/User_Manual_JP/Settings/api_keys.html) / [Twilio 公式（英語）](https://www.twilio.com/docs/sendgrid/ui/account-and-settings/api-keys) |
| **Sentry** | https://sentry.io/ | - | [Auth Tokens（英語）](https://docs.sentry.io/account/auth-tokens/) / [Internal Integration（英語）](https://docs.sentry.io/integrations/integration-platform/internal-integration/) |
| **Slack** | https://slack.com/ | [公式ヘルプ](https://slack.com/intl/ja-jp/help/articles/360003125231-%E3%83%AF%E3%83%BC%E3%82%AF%E3%82%B9%E3%83%9A%E3%83%BC%E3%82%B9%E3%81%8B%E3%82%89%E3%82%A2%E3%83%97%E3%83%AA%E3%81%A8%E3%82%AB%E3%82%B9%E3%82%BF%E3%83%A0%E3%82%A4%E3%83%B3%E3%83%86%E3%82%B0%E3%83%AC%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%82%92%E5%89%8A%E9%99%A4%E3%81%99%E3%82%8B) | - |
| **SmartHR** | https://smarthr.jp/ | [連携停止（要ログイン）](https://support.smarthr.jp/ja/help/articles/a315cdcf-3e83-469b-ac92-ed3ebb44d0aa/) / [連携アプリ削除（要ログイン）](https://support.smarthr.jp/ja/help/articles/6b4687dd-d00d-45a2-b8fc-293d071fb956/) | [アクセストークン（要ログイン）](https://support.smarthr.jp/ja/help/articles/360026266033/) |
| **Snyk** | https://snyk.io/ | - | [API トークン（英語）](https://docs.snyk.io/developer-tools/snyk-api/authentication-for-api/revoke-and-regenerate-a-snyk-api-token) / [PAT（英語）](https://docs.snyk.io/developer-tools/snyk-api/authentication-for-api/personal-access-tokens-pats) / [Service Account（英語）](https://docs.snyk.io/platform-administration/service-accounts/service-accounts) |
| **Trello** | https://trello.com/ | [トークンの取り消し](https://support.atlassian.com/ja/trello/docs/revoking-a-trello-token/) | [トークンの取り消し](https://support.atlassian.com/ja/trello/docs/revoking-a-trello-token/) |
| **Vercel** | https://vercel.com/ | [Integration 解除（英語）](https://vercel.com/docs/integrations/install-an-integration/product-integration) | [Access tokens（英語）](https://vercel.com/docs/accounts/access-tokens) |
| **Webex** | https://www.webex.com/ | [アクセス取り消し](https://help.webex.com/ja-jp/article/osit0i/Webex-Meetings-%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%8B%E3%82%89%E3%81%AE%E3%82%B5%E3%83%BC%E3%83%89%E3%83%91%E3%83%BC%E3%83%86%E3%82%A3%E7%B5%B1%E5%90%88%E3%82%92%E5%8F%96%E3%82%8A%E6%B6%88%E3%81%99) / [Control Hub 設定](https://help.webex.com/ja-jp/article/4c30cx/%E3%82%B3%E3%83%B3%E3%83%88%E3%83%AD%E3%83%BC%E3%83%AB%E3%83%8F%E3%83%96%E3%81%A7-Webex-%E3%82%B5%E3%82%A4%E3%83%88%E3%81%AE%E3%82%B5%E3%83%BC%E3%83%89%E3%83%91%E3%83%BC%E3%83%86%E3%82%A3%E7%B5%B1%E5%90%88%E3%82%92%E8%A8%AD%E5%AE%9A%E3%81%97%E3%81%BE%E3%81%99) | - |
| **Wrike** | https://www.wrike.com/ | [OAuth 2.0（英語）](https://developers.wrike.com/docs/oauth-20-authorization) | [Wrike API](https://help.wrike.com/hc/ja/articles/210409445-Wrike-API) |
| **X-point Cloud** | https://www.atled.jp/xpoint_cloud/ | [REST API 利用ガイド](https://atled-workflow.github.io/X-point-doc/api/doc/manual.html) | [REST API 利用ガイド](https://atled-workflow.github.io/X-point-doc/api/doc/manual.html) |
| **Zapier** | https://zapier.com/ | [App Connections 管理（英語）](https://help.zapier.com/hc/en-us/articles/8496290788109-Manage-your-app-connections) | - |
| **Zendesk** | https://www.zendesk.com/ | [外部 OAuth クライアント](https://support.zendesk.com/hc/ja/articles/9447118302362) | [API トークン管理](https://support.zendesk.com/hc/ja/articles/4408889192858-Zendesk-API%E3%81%B8%E3%81%AEAPI%E3%83%88%E3%83%BC%E3%82%AF%E3%83%B3%E3%81%AE%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9%E7%AE%A1%E7%90%86) |
| **Zoom** | https://www.zoom.com/ | [Marketplace アプリ管理](https://support.zoom.com/hc/ja/article?id=zm_kb&sysparm_article=KB0060124) / [Server-to-Server OAuth（英語）](https://developers.zoom.us/docs/internal-apps/s2s-oauth/) | - |
| **カオナビ** | https://www.kaonavi.jp/ | - | [API v2 仕様](https://developer.kaonavi.jp/api/v2.0/index.html) |
| **ジョブカンワークフロー** | https://wf.jobcan.ne.jp/ | - | [ワークフロー API Token](https://jobcanwf.zendesk.com/hc/ja/articles/360004561354-%E3%82%B8%E3%83%A7%E3%83%96%E3%82%AB%E3%83%B3%E7%B5%8C%E8%B2%BB%E7%B2%BE%E7%AE%97-%E3%83%AF%E3%83%BC%E3%82%AF%E3%83%95%E3%83%AD%E3%83%BC%E3%81%AE%E8%AA%8D%E8%A8%BC%E3%82%B3%E3%83%BC%E3%83%89-API-Token-%E3%82%92%E5%8F%96%E5%BE%97%E3%81%99%E3%82%8B) |
| **セキュリオ** | https://www.lrm.jp/seculio/ | - | [SCIM トークン再発行手順](https://support.lrm.jp/hc/ja/articles/65044599159961--%E6%B3%A8%E6%84%8F%E5%96%9A%E8%B5%B7-Josys%E9%80%A3%E6%90%BA%E3%82%92%E3%81%94%E5%88%A9%E7%94%A8%E3%81%AE%E3%81%8A%E5%AE%A2%E6%A7%98%E3%81%B8-SCIM-API%E3%83%88%E3%83%BC%E3%82%AF%E3%83%B3%E5%86%8D%E7%99%BA%E8%A1%8C%E3%81%AE%E3%81%8A%E9%A1%98%E3%81%84) / [SCIM 仕様書](https://support.lrm.jp/hc/ja/articles/39998469477273-SCIM-API-%E4%BB%95%E6%A7%98%E6%9B%B8) |
| **ハーモス勤怠** | https://hrmos.co/kintai/ | - | [API KEY（Secret Key）設定](https://atdguide.hrmos.co/hc/ja/articles/58758614047769-%E3%82%B7%E3%82%B9%E3%83%86%E3%83%A0%E8%A8%AD%E5%AE%9A%E7%94%BB%E9%9D%A2%E3%81%AE-API-KEY%E3%81%AE%E8%A8%AD%E5%AE%9A-Secret-Key-%E3%81%A8%E3%81%AF) |
| **バクラク** | https://bakuraku.jp/ | - | [公式ヘルプ（要ログイン）](https://bakuraku-id.layerx.jp/hc/ja) |
| **マネーフォワード クラウド人事管理** | https://biz.moneyforward.com/employee/ | [連携中アプリの解除（アプリポータル）](https://biz.moneyforward.com/support/app-portal/guide/g016.html) | - |
| **マネーフォワード クラウド会計Plus（コストデータ）** | https://biz.moneyforward.com/accounting/plus/ | [連携中アプリの解除（アプリポータル）](https://biz.moneyforward.com/support/app-portal/guide/g016.html) | - |
| **マネーフォワード クラウド債務支払** | https://biz.moneyforward.com/payable/ | [連携中アプリの解除（アプリポータル）](https://biz.moneyforward.com/support/app-portal/guide/g016.html) / [API 連携（開発者向け）](https://biz.moneyforward.com/support/payable/faq/setting/se05.html) | - |
| **マネーフォワード クラウド勤怠Plus（旧AKASHI）** | https://biz.moneyforward.com/attendance-plus/ | - | [公開 API 設定（利用停止）](https://akashi.zendesk.com/hc/ja/articles/115004379053-%E5%BE%93%E6%A5%AD%E5%93%A1%E8%A8%AD%E5%AE%9A) / [公開 API 仕様](https://akashi.zendesk.com/hc/ja/articles/115000475854-%E3%83%9E%E3%83%8D%E3%83%BC%E3%83%95%E3%82%A9%E3%83%AF%E3%83%BC%E3%83%89-%E3%82%AF%E3%83%A9%E3%82%A6%E3%83%89%E5%8B%A4%E6%80%A0Plus-%E5%85%AC%E9%96%8BAPI-%E4%BB%95%E6%A7%98) |
| **マネーフォワード クラウド経費** | https://biz.moneyforward.com/expense/ | [連携中アプリの解除（アプリポータル）](https://biz.moneyforward.com/support/app-portal/guide/g016.html) / [API 連携（開発者向け）](https://biz.moneyforward.com/support/expense/faq/setting/se09.html) | - |
| **マネーフォワード クラウド連結会計** | https://biz.moneyforward.com/consolidated-accounting/ | [連携中アプリの解除（アプリポータル）](https://biz.moneyforward.com/support/app-portal/guide/g016.html) | - |
| **マネーフォワード ビジネスカード（旧称：マネーフォワード Pay for Business）** | https://biz.moneyforward.com/biz-pay/ | [連携中アプリの解除（アプリポータル）](https://biz.moneyforward.com/support/app-portal/guide/g016.html) | - |
| **マネーフォワードクラウド給与** | https://biz.moneyforward.com/payroll/ | - | [外部システム連携用識別子（API KEY）](https://biz.moneyforward.com/support/ac-plus/guide/business/mf_series_payroll.html) / [API キー削除（アプリポータル）](https://biz.moneyforward.com/support/app-portal/guide/g017.html) |

---

## コントリビューション（情報追加・修正）

[`services.yaml`](services.yaml) に以下の形式で追記して Pull Request をお送りください（`oauth` / `api` は該当する方のみで構いません。`main` へのマージ後、日次の GitHub Actions により `README.md` 更新用の PR が自動作成されます）。

```yaml
- name: サービス名
  url: https://example.com/
  oauth:
    - label: OAuth 連携解除手順
      url: https://docs.example.com/oauth
  api:
    - label: API キー無効化手順
      url: https://docs.example.com/api
```

---

## ライセンス

[CC0 1.0 Universal](LICENSE)（パブリックドメイン相当）で公開しています。社内マニュアルやチェックリストへの転載・改変もご自由にどうぞ。
