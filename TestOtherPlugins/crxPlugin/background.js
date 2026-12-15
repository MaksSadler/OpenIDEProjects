var Gs = Object.create;
var vt = Object.defineProperty;
var Bs = Object.getOwnPropertyDescriptor;
var $s = Object.getOwnPropertyNames;
var Ks = Object.getPrototypeOf,
    ks = Object.prototype.hasOwnProperty;
var Ws = (e, t) => () => (e && (t = e((e = 0))), t);
var x = (e, t) => () => (t || e((t = { exports: {} }).exports, t), t.exports);
var Hs = (e, t, r, i) => {
    if ((t && typeof t == "object") || typeof t == "function")
        for (let s of $s(t))
            !ks.call(e, s) &&
                s !== r &&
                vt(e, s, {
                    get: () => t[s],
                    enumerable: !(i = Bs(t, s)) || i.enumerable,
                });
    return e;
};
var xt = (e, t, r) => (
    (r = e != null ? Gs(Ks(e)) : {}),
    Hs(
        t || !e || !e.__esModule
            ? vt(r, "default", { value: e, enumerable: !0 })
            : r,
        e,
    )
);
var T,
    a = Ws(() => {
        T = {
            CI_SERVER_REVISION: "5b0f045d19f",
            FF_USE_WINDOWS_LEGACY_PROCESS_STRATEGY: "false",
            DOCKER_ENV_CI_PROJECT_NAMESPACE_ID: "1416914",
            GITLAB_USER_LOGIN: "waddah90",
            DOCKER_ENV_CI_PIPELINE_CREATED_AT: "2026-10-06T14:15:24Z",
            CI_COMMIT_SHORT_SHA: "82cedf1d",
            FF_SCRIPT_SECTIONS: "false",
            CI_SERVER_VERSION_PATCH: "0",
            FF_POSIXLY_CORRECT_ESCAPES: "false",
            DOCKER_ENV_FF_USE_POWERSHELL_PATH_RESOLVER: "false",
            CI_DEPENDENCY_PROXY_PASSWORD: "glcbt-74_TRZxs3Tu4UmDqwtPnkBS",
            DOCKER_ENV_CI_JOB_RETRY_COUNT: "0",
            DOCKER_NAME:
                "/runner-t3uuzlgc-project-47610318-concurrent-0-448c039615fed462-build/docker",
            DOCKER_ENV_CI_JOB_NAME_SLUG: "pack-prod",
            DOCKER_ENV_FF_GIT_URLS_WITHOUT_TOKENS: "false",
            CI_DEPENDENCY_PROXY_SERVER: "gitlab.com:443",
            DOCKER_ENV_CI_CONCURRENT_PROJECT_ID: "0",
            DOCKER_PORT_2375_TCP_END: "tcp://172.17.0.2:2376",
            DOCKER_ENV_CI_PIPELINE_URL:
                "https://gitlab.com/ocenkamobi/om-helper-ext/-/pipelines/2918238919",
            CI_JOB_STARTED_AT_SLUG: "2026-10-06t14-18-48z",
            FF_USE_DUMB_INIT_WITH_KUBERNETES_EXECUTOR: "false",
            npm_config_user_agent:
                "npm/11.6.2 node/v25.2.1 linux x64 workspaces/false ci/gitlab-ci",
            CI_PROJECT_NAME: "om-helper-ext",
            FF_USE_LEGACY_S3_CACHE_ADAPTER: "false",
            DOCKER_ENV_CI_SERVER_VERSION_MINOR: "5",
            DOCKER_ENV_CI_RUNNER_DESCRIPTION: "OM Contabo Runner",
            DOCKER_ENV_CI_JOB_STARTED_AT: "2026-10-06T14:18:48Z",
            CI_SERVER_PROTOCOL: "https",
            FF_USE_LEGACY_KUBERNETES_EXECUTION_STRATEGY: "false",
            CI_RUNNER_REVISION: "c4cbe9dd",
            FF_LOG_IMAGES_CONFIGURED_FOR_JOB: "false",
            CI: "true",
            NODE_VERSION: "25.2.1",
            DOCKER_ENV_CI_PROJECT_VISIBILITY: "private",
            DOCKER_ENV_CI_PROJECT_TITLE: "om-helper-ext",
            HOSTNAME: "runner-t3uuzlgc-project-47610318-concurrent-0",
            DOCKER_ENV_CI_COMMIT_TITLE: "bump version to 4.39.0",
            YARN_VERSION: "1.22.22",
            DOCKER_ENV_FF_USE_ADVANCED_POD_SPEC_CONFIGURATION: "false",
            DOCKER_PORT_2375_TCP: "tcp://172.17.0.2:2375",
            CI_COMMIT_DESCRIPTION: "",
            CI_JOB_STAGE: "pack_prod",
            DOCKER_ENV_FF_USE_POD_ACTIVE_DEADLINE_SECONDS: "true",
            CI_PROJECT_DESCRIPTION: "",
            npm_node_execpath: "/usr/local/bin/node",
            DOCKER_ENV_FF_TEST_FEATURE: "false",
            DOCKER_ENV_FF_USE_INIT_WITH_DOCKER_EXECUTOR: "false",
            DOCKER_PORT_2376_TCP: "tcp://172.17.0.2:2376",
            CI_SERVER_VERSION: "19.5.0-pre",
            SHLVL: "1",
            DOCKER_ENV_CI_SERVER: "yes",
            CI_DEPENDENCY_PROXY_USER: "gitlab-ci-token",
            DOCKER_ENV_CI_JOB_GROUP_NAME: "pack_prod",
            npm_config_noproxy: "",
            DOCKER_ENV_CI_PROJECT_REPOSITORY_LANGUAGES:
                "html,typescript,javascript,shell",
            FF_DISABLE_POWERSHELL_STDIN: "false",
            DOCKER_ENV_CI_PAGES_URL:
                "https://ocenkamobi.gitlab.io/om-helper-ext",
            DOCKER_ENV_CI_PROJECT_TOPICS: "",
            HOME: "/root",
            FF_DISABLE_AUTOMATIC_TOKEN_ROTATION: "false",
            CI_PROJECT_ROOT_NAMESPACE: "ocenkamobi",
            FF_CLEAN_UP_FAILED_CACHE_EXTRACT: "false",
            OLDPWD: "/",
            DOCKER_ENV_GITLAB_FEATURES:
                "ldap_group_sync,multiple_ldap_servers,seat_link,seat_usage_quotas,pipelines_usage_quotas,transfer_usage_quotas,zoekt_code_search,usage_billing,repository_size_limit,elastic_search,admin_audit_log,auditor_user,custom_file_templates,custom_project_templates,data_management,db_load_balancing,default_branch_protection_restriction_in_groups,extended_audit_events,external_authorization_service_api_management,geo,instance_level_scim,ldap_group_sync_filter,object_storage,pages_size_limit,project_aliases,disable_private_profiles,password_complexity,amazon_q,enterprise_templates,git_abuse_rate_limit,integrations_allow_list,required_ci_templates,runner_maintenance_note,runner_performance_insights,runner_upgrade_management,observability_alerts",
            FF_NETWORK_PER_BUILD: "false",
            DOCKER_ENV_FF_SECRET_RESOLVING_FAILS_IF_MISSING: "true",
            CI_COMMIT_REF_NAME: "master",
            CI_SERVER_HOST: "gitlab.com",
            CI_JOB_ID: "16971872978",
            DOCKER_ENV_CI_COMMIT_AUTHOR: "Waddah <waddah.ja@gmail.com>",
            DOCKER_ENV_CI_SERVER_FQDN: "gitlab.com",
            npm_package_json: "/builds/ocenkamobi/om-helper-ext/package.json",
            CI_RUNNER_VERSION: "17.9.0",
            DOCKER_ENV_CI_RUNNER_SHORT_TOKEN: "t3_UuzLgc",
            CI_PIPELINE_SOURCE: "push",
            DOCKER_ENV_CI_JOB_IMAGE: "node:latest",
            DOCKER_ENV_CI_PAGES_DOMAIN: "gitlab.io",
            DOCKER_ENV_CI_PROJECT_ROOT_NAMESPACE_SLUG: "ocenkamobi",
            DOCKER_ENV_CI_TRACEPARENT:
                "00-000000000000000000000000adf0cac7-75adbcb48e72e1c4-01",
            DOCKER_ENV_GITLAB_CI: "true",
            FF_RESOLVE_FULL_TLS_CHAIN: "false",
            FF_SKIP_NOOP_BUILD_STAGES: "true",
            DOCKER_ENV_CI_PROJECT_CLASSIFICATION_LABEL: "",
            FF_USE_WINDOWS_JOB_OBJECT: "false",
            DOCKER_ENV_CI_JOB_TIMEOUT: "3600",
            DOCKER_ENV_CI_PIPELINE_NAME: "",
            CI_DEFAULT_BRANCH: "master",
            DOCKER_ENV_CI_COMMIT_BRANCH: "master",
            CI_BUILDS_DIR: "/builds",
            CI_SERVER_VERSION_MAJOR: "19",
            FF_USE_FASTZIP: "false",
            CI_REGISTRY_PASSWORD: "glcbt-74_TRZxs3Tu4UmDqwtPnkBS",
            CI_COMMIT_REF_PROTECTED: "true",
            CI_SERVER_URL: "https://gitlab.com",
            CI_TEMPLATE_REGISTRY_HOST: "registry.gitlab.com",
            DOCKER_ENV_CI_API_GRAPHQL_URL: "https://gitlab.com/api/graphql",
            DOCKER_ENV_CI_RUNNER_ID: "44957007",
            DOCKER_ENV_FF_ENABLE_BASH_EXIT_CODE_CHECK: "false",
            npm_config_userconfig: "/root/.npmrc",
            npm_config_local_prefix: "/builds/ocenkamobi/om-helper-ext",
            DOCKER_ENV_CI_DEPENDENCY_PROXY_DIRECT_GROUP_IMAGE_PREFIX:
                "gitlab.com:443/ocenkamobi/dependency_proxy/containers",
            DOCKER_ENV_CI_DEFAULT_BRANCH_SLUG: "master",
            GITLAB_FEATURES:
                "ldap_group_sync,multiple_ldap_servers,seat_link,seat_usage_quotas,pipelines_usage_quotas,transfer_usage_quotas,zoekt_code_search,usage_billing,repository_size_limit,elastic_search,admin_audit_log,auditor_user,custom_file_templates,custom_project_templates,data_management,db_load_balancing,default_branch_protection_restriction_in_groups,extended_audit_events,external_authorization_service_api_management,geo,instance_level_scim,ldap_group_sync_filter,object_storage,pages_size_limit,project_aliases,disable_private_profiles,password_complexity,amazon_q,enterprise_templates,git_abuse_rate_limit,integrations_allow_list,required_ci_templates,runner_maintenance_note,runner_performance_insights,runner_upgrade_management,observability_alerts",
            CI_REGISTRY_IMAGE: "registry.gitlab.com/ocenkamobi/om-helper-ext",
            DOCKER_ENV_CI_API_V4_URL: "https://gitlab.com/api/v4",
            CI_PROJECT_ID: "47610318",
            DOCKER_ENV_CI_REGISTRY: "registry.gitlab.com",
            CI_COMMIT_MESSAGE_IS_TRUNCATED: "false",
            CI_COMMIT_SHA: "82cedf1d0f76f93888fcf12ba38a9dcf33c8a881",
            DOCKER_ENV_FF_POSIXLY_CORRECT_ESCAPES: "false",
            DOCKER_ENV_CI_PIPELINE_IID: "522",
            DOCKER_ENV_FF_SCRIPT_SECTIONS: "false",
            GITLAB_CI: "true",
            DOCKER_ENV_FF_USE_WINDOWS_LEGACY_PROCESS_STRATEGY: "false",
            FF_USE_LEGACY_GCS_CACHE_ADAPTER: "false",
            COLOR: "0",
            FF_RETRIEVE_POD_WARNING_EVENTS: "true",
            DOCKER_ENV_CI_RUNNER_EXECUTABLE_ARCH: "linux/amd64",
            DOCKER_ENV_CI_TRACESTATE:
                "gitlab=pipeline:2918238919;job:16971872978",
            DOCKER_ENV_CI_JOB_URL:
                "https://gitlab.com/ocenkamobi/om-helper-ext/-/jobs/16971872978",
            CI_JOB_TAGS: "[]",
            CI_CONCURRENT_ID: "0",
            DOCKER_ENV_CI_SERVER_SHELL_SSH_HOST: "gitlab.com",
            CI_REGISTRY_USER: "gitlab-ci-token",
            FF_USE_DOCKER_AUTOSCALER_DIAL_STDIO: "true",
            CI_SERVER_PORT: "443",
            FF_DISABLE_UMASK_FOR_DOCKER_EXECUTOR: "false",
            DOCKER_ENV_FF_USE_DUMB_INIT_WITH_KUBERNETES_EXECUTOR: "false",
            CI_PROJECT_PATH: "ocenkamobi/om-helper-ext",
            CI_PROJECT_DIR: "/builds/ocenkamobi/om-helper-ext",
            DOCKER_ENV_FF_USE_LEGACY_KUBERNETES_EXECUTION_STRATEGY: "false",
            DOCKER_ENV_FF_LOG_IMAGES_CONFIGURED_FOR_JOB: "false",
            DOCKER_ENV_FF_USE_LEGACY_S3_CACHE_ADAPTER: "false",
            DOCKER_ENV_CI_DISPOSABLE_ENVIRONMENT: "true",
            DOCKER_ENV_CI_COMMIT_REF_SLUG: "master",
            CI_PROJECT_NAMESPACE: "ocenkamobi",
            FF_WAIT_FOR_POD_TO_BE_REACHABLE: "false",
            DOCKER_ENV_CI_RUNNER_TAGS: "[]",
            FF_ENABLE_JOB_CLEANUP: "false",
            CI_COMMIT_TIMESTAMP: "2026-10-06T18:15:16+04:00",
            _: "/usr/local/bin/npm",
            npm_config_prefix: "/usr/local",
            npm_config_npm_version: "11.6.2",
            CI_SERVER_NAME: "GitLab",
            DOCKER_ENV_CI_PROJECT_URL:
                "https://gitlab.com/ocenkamobi/om-helper-ext",
            CI_CONFIG_REF_URI:
                "gitlab.com/ocenkamobi/om-helper-ext//.gitlab-ci.yml@refs/heads/master",
            DOCKER_ENV_CI_CONFIG_PATH: ".gitlab-ci.yml",
            DOCKER_ENV_CI_PIPELINE_ID: "2918238919",
            FF_USE_DIRECT_DOWNLOAD: "true",
            DOCKER_ENV_CI_COMMIT_BEFORE_SHA:
                "ef81eeec3faf818546461ad37089628f48d763b9",
            DOCKER_ENV_CI_PROJECT_PATH_SLUG: "ocenkamobi-om-helper-ext",
            DOCKER_ENV_CI_SERVER_TLS_CA_FILE:
                "/builds/ocenkamobi/om-helper-ext.tmp/CI_SERVER_TLS_CA_FILE",
            CI_JOB_TOKEN: "glcbt-74_TRZxs3Tu4UmDqwtPnkBS",
            FF_USE_DYNAMIC_TRACE_FORCE_SEND_INTERVAL: "false",
            CI_NODE_TOTAL: "1",
            DOCKER_ENV_FF_CLEAN_UP_FAILED_CACHE_EXTRACT: "false",
            DOCKER_ENV_CI_PROJECT_NAMESPACE_SLUG: "ocenkamobi",
            DOCKER_ENV_FF_DISABLE_POWERSHELL_STDIN: "false",
            CI_PROJECT_NAMESPACE_ID: "1416914",
            DOCKER_ENV_FF_DISABLE_AUTOMATIC_TOKEN_ROTATION: "false",
            CI_PIPELINE_CREATED_AT: "2026-10-06T14:15:24Z",
            DOCKER_ENV_GITLAB_USER_EMAIL: "waddahjarad@hotmail.com",
            DOCKER_ENV_CI_COMMIT_MESSAGE: `bump version to 4.39.0
`,
            npm_config_cache: "/root/.npm",
            CI_JOB_NAME_SLUG: "pack-prod",
            RUNNER_TEMP_PROJECT_DIR: "/builds/ocenkamobi/om-helper-ext.tmp",
            CI_JOB_RETRY_COUNT: "0",
            CI_CONCURRENT_PROJECT_ID: "0",
            DOCKER_ENV_CI_PAGES_HOSTNAME: "ocenkamobi.gitlab.io",
            DOCKER_ENV_FF_NETWORK_PER_BUILD: "false",
            DOCKER_ENV_CI_DEPENDENCY_PROXY_GROUP_IMAGE_PREFIX:
                "gitlab.com:443/ocenkamobi/dependency_proxy/containers",
            DOCKER_ENV_CI_COMMIT_USER_LOGIN: "",
            DOCKER_ENV_TZ: "Etc/GMT-3",
            DOCKER_ENV_CI_JOB_STATUS: "running",
            DOCKER_ENV_CI_SERVER_SHELL_SSH_PORT: "22",
            DOCKER_ENV_CI_JOB_NAME: "pack_prod",
            DOCKER_PORT_2375_TCP_PORT_START: "2375",
            CI_PIPELINE_URL:
                "https://gitlab.com/ocenkamobi/om-helper-ext/-/pipelines/2918238919",
            FF_KUBERNETES_HONOR_ENTRYPOINT: "false",
            DOCKER_ENV_FF_RESOLVE_FULL_TLS_CHAIN: "false",
            npm_config_node_gyp:
                "/usr/local/lib/node_modules/npm/node_modules/node-gyp/bin/node-gyp.js",
            PATH: "/builds/ocenkamobi/om-helper-ext/node_modules/.bin:/builds/ocenkamobi/node_modules/.bin:/builds/node_modules/.bin:/node_modules/.bin:/usr/local/lib/node_modules/npm/node_modules/@npmcli/run-script/lib/node-gyp-bin:/builds/ocenkamobi/om-helper-ext/node_modules/.bin:/builds/ocenkamobi/node_modules/.bin:/builds/node_modules/.bin:/node_modules/.bin:/usr/local/lib/node_modules/npm/node_modules/@npmcli/run-script/lib/node-gyp-bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
            CI_RUNNER_DESCRIPTION: "OM Contabo Runner",
            CI_SERVER_VERSION_MINOR: "5",
            DOCKER_ENV_CI_SERVER_VERSION_PATCH: "0",
            DOCKER_ENV_FF_SKIP_NOOP_BUILD_STAGES: "true",
            FF_EXPORT_HIGH_CARDINALITY_METRICS: "false",
            DOCKER_ENV_DIND_COMMIT: "8d9e3502aba39127e4d12196dae16d306f76993d",
            DOCKER_ENV_CI_SERVER_REVISION: "5b0f045d19f",
            DOCKER_ENV_CI_COMMIT_SHORT_SHA: "82cedf1d",
            CI_JOB_STARTED_AT: "2026-10-06T14:18:48Z",
            DOCKER_ENV_FF_USE_WINDOWS_JOB_OBJECT: "false",
            DOCKER_ENV_FF_USE_FASTZIP: "false",
            NODE: "/usr/local/bin/node",
            npm_package_name: "website-parser-extension",
            GITLAB_USER_EMAIL: "waddahjarad@hotmail.com",
            DOCKER_ENV_CI_DEPENDENCY_PROXY_SERVER: "gitlab.com:443",
            FF_USE_NEW_BASH_EVAL_STRATEGY: "false",
            FF_MASK_ALL_DEFAULT_TOKENS: "true",
            FF_DISABLE_UMASK_FOR_KUBERNETES_EXECUTOR: "false",
            CI_PROJECT_VISIBILITY: "private",
            CI_COMMIT_TITLE: "bump version to 4.39.0",
            CI_PROJECT_TITLE: "om-helper-ext",
            CI_SERVER: "yes",
            FF_USE_GIT_BUNDLE_URIS: "true",
            CI_JOB_GROUP_NAME: "pack_prod",
            FF_USE_NATIVE_STEPS: "false",
            FF_USE_FLEETING_ACQUIRE_HEARTBEATS: "false",
            DOCKER_ENV_CI_JOB_STARTED_AT_SLUG: "2026-10-06t14-18-48z",
            YC_SECRET: "YCPRFJq0i9m46_gk7yZeWgPr9pGQs4UijQqW922z",
            CI_PROJECT_TOPICS: "",
            DOCKER_ENV_CI_RUNNER_REVISION: "c4cbe9dd",
            DOCKER_ENV_FF_USE_LEGACY_GCS_CACHE_ADAPTER: "false",
            DOCKER_ENV_CI_SERVER_PROTOCOL: "https",
            FF_TIMESTAMPS: "false",
            DOCKER_ENV_CI: "true",
            CI_PAGES_URL: "https://ocenkamobi.gitlab.io/om-helper-ext",
            DOCKER_ENV_CI_PROJECT_NAME: "om-helper-ext",
            CI_PROJECT_REPOSITORY_LANGUAGES: "html,typescript,javascript,shell",
            DOCKER_ENV_CI_PROJECT_DESCRIPTION: "",
            DOCKER_ENV_CI_JOB_STAGE: "pack_prod",
            FF_SET_PERMISSIONS_BEFORE_CLEANUP: "true",
            DOCKER_ENV_CI_COMMIT_DESCRIPTION: "",
            FF_PRINT_POD_EVENTS: "false",
            CI_SERVER_FQDN: "gitlab.com",
            CI_COMMIT_AUTHOR: "Waddah <waddah.ja@gmail.com>",
            DOCKER_ENV_FF_RETRIEVE_POD_WARNING_EVENTS: "true",
            DOCKER_ENV_GITLAB_USER_NAME: "Waddah",
            npm_lifecycle_script:
                "npm run clean && node esbuild.config.mjs -prod",
            CI_RUNNER_SHORT_TOKEN: "t3_UuzLgc",
            DOCKER_ENV_FF_USE_DOCKER_AUTOSCALER_DIAL_STDIO: "true",
            DOCKER_ENV_FF_DISABLE_UMASK_FOR_DOCKER_EXECUTOR: "false",
            CI_TRACEPARENT:
                "00-000000000000000000000000adf0cac7-75adbcb48e72e1c4-01",
            CI_PAGES_DOMAIN: "gitlab.io",
            DOCKER_ENV_CI_DEPENDENCY_PROXY_USER: "gitlab-ci-token",
            DOCKER_ENV_CI_SERVER_VERSION: "19.5.0-pre",
            CI_PROJECT_ROOT_NAMESPACE_SLUG: "ocenkamobi",
            CI_JOB_IMAGE: "node:latest",
            CI_PIPELINE_NAME: "",
            CI_JOB_TIMEOUT: "3600",
            DOCKER_ENV_CI_PROJECT_ROOT_NAMESPACE: "ocenkamobi",
            CI_REPOSITORY_URL:
                "https://gitlab-ci-token:glcbt-74_TRZxs3Tu4UmDqwtPnkBS@gitlab.com/ocenkamobi/om-helper-ext.git",
            GITLAB_ENV:
                "/builds/ocenkamobi/om-helper-ext.tmp/gitlab_runner_env",
            CI_COMMIT_BRANCH: "master",
            CI_PROJECT_CLASSIFICATION_LABEL: "",
            npm_package_version: "1.0.0",
            npm_lifecycle_event: "build",
            FF_USE_POWERSHELL_PATH_RESOLVER: "false",
            CI_API_GRAPHQL_URL: "https://gitlab.com/api/graphql",
            DOCKER_ENV_CI_COMMIT_REF_NAME: "master",
            DOCKER_ENV_CI_SERVER_HOST: "gitlab.com",
            FF_GIT_URLS_WITHOUT_TOKENS: "false",
            DOCKER_ENV_FF_WAIT_FOR_POD_TO_BE_REACHABLE: "false",
            CI_RUNNER_ID: "44957007",
            DOCKER_ENV_CI_JOB_ID: "16971872978",
            EXT_PEM: "/builds/ocenkamobi/om-helper-ext.tmp/EXT_PEM",
            DOCKER_ENV_FF_ENABLE_JOB_CLEANUP: "false",
            CI_DEFAULT_BRANCH_SLUG: "master",
            CI_API_V4_URL: "https://gitlab.com/api/v4",
            DOCKER_ENV_FF_USE_DIRECT_DOWNLOAD: "true",
            CI_DEPENDENCY_PROXY_DIRECT_GROUP_IMAGE_PREFIX:
                "gitlab.com:443/ocenkamobi/dependency_proxy/containers",
            DOCKER_PORT_2375_TCP_START: "tcp://172.17.0.2:2375",
            DOCKER_ENV_CI_RUNNER_VERSION: "17.9.0",
            CI_REGISTRY: "registry.gitlab.com",
            DOCKER_ENV_CI_PIPELINE_SOURCE: "push",
            GITLAB_USER_NAME: "Waddah",
            DOCKER_ENV_FF_USE_DYNAMIC_TRACE_FORCE_SEND_INTERVAL: "false",
            DOCKER_ENV_CI_BUILDS_DIR: "/builds",
            DOCKER_ENV_CI_SERVER_VERSION_MAJOR: "19",
            CI_PIPELINE_IID: "522",
            DOCKER_ENV_CI_DEFAULT_BRANCH: "master",
            CI_RUNNER_EXECUTABLE_ARCH: "linux/amd64",
            DOCKER_ENV_CI_SERVER_URL: "https://gitlab.com",
            FF_USE_POD_ACTIVE_DEADLINE_SECONDS: "true",
            DOCKER_ENV_CI_COMMIT_REF_PROTECTED: "true",
            FF_USE_ADVANCED_POD_SPEC_CONFIGURATION: "false",
            DOCKER_ENV_CI_TEMPLATE_REGISTRY_HOST: "registry.gitlab.com",
            CI_SERVER_SHELL_SSH_HOST: "gitlab.com",
            CI_JOB_URL:
                "https://gitlab.com/ocenkamobi/om-helper-ext/-/jobs/16971872978",
            CI_TRACESTATE: "gitlab=pipeline:2918238919;job:16971872978",
            DOCKER_PORT_2375_TCP_ADDR: "172.17.0.2",
            FF_USE_INIT_WITH_DOCKER_EXECUTOR: "false",
            DOCKER_ENV_CI_COMMIT_MESSAGE_IS_TRUNCATED: "false",
            DOCKER_PORT_2376_TCP_ADDR: "172.17.0.2",
            DOCKER_ENV_FF_KUBERNETES_HONOR_ENTRYPOINT: "false",
            FF_TEST_FEATURE: "false",
            DOCKER_PORT_2375_TCP_PORT_END: "2376",
            DOCKER_ENV_CI_PROJECT_ID: "47610318",
            DOCKER_ENV_CI_REGISTRY_IMAGE:
                "registry.gitlab.com/ocenkamobi/om-helper-ext",
            npm_config_globalconfig: "/usr/local/etc/npmrc",
            npm_config_init_module: "/root/.npm-init.js",
            DOCKER_ENV_CI_COMMIT_SHA:
                "82cedf1d0f76f93888fcf12ba38a9dcf33c8a881",
            CI_COMMIT_REF_SLUG: "master",
            DOCKER_ENV_GITLAB_USER_ID: "8568393",
            PWD: "/builds/ocenkamobi/om-helper-ext",
            DOCKER_ENV_DOCKER_VERSION: "28.1.1",
            CI_DISPOSABLE_ENVIRONMENT: "true",
            DEV_ENV_FILE: "/builds/ocenkamobi/om-helper-ext.tmp/DEV_ENV_FILE",
            DOCKER_ENV_FF_EXPORT_HIGH_CARDINALITY_METRICS: "false",
            npm_execpath: "/usr/local/lib/node_modules/npm/bin/npm-cli.js",
            DOCKER_ENV_CI_JOB_TAGS: "[]",
            DOCKER_ENV_FF_MASK_ALL_DEFAULT_TOKENS: "true",
            DOCKER_PORT_2375_TCP_PORT: "2375",
            DOCKER_ENV_DOCKER_TLS_CERTDIR: "/certs",
            CI_RUNNER_TAGS: "[]",
            DOCKER_ENV_FF_USE_NEW_BASH_EVAL_STRATEGY: "false",
            DOCKER_ENV_FF_DISABLE_UMASK_FOR_KUBERNETES_EXECUTOR: "false",
            DOCKER_ENV_CI_CONCURRENT_ID: "0",
            FF_SECRET_RESOLVING_FAILS_IF_MISSING: "true",
            DOCKER_ENV_RUNNER_TEMP_PROJECT_DIR:
                "/builds/ocenkamobi/om-helper-ext.tmp",
            npm_config_global_prefix: "/usr/local",
            DOCKER_ENV_CI_REGISTRY_USER: "gitlab-ci-token",
            DOCKER_ENV_CI_SERVER_PORT: "443",
            DOCKER_PORT_2375_TCP_PROTO: "tcp",
            CI_PIPELINE_ID: "2918238919",
            DOCKER_ENV_FF_USE_FLEETING_ACQUIRE_HEARTBEATS: "false",
            DOCKER_ENV_GITLAB_USER_LOGIN: "waddah90",
            CI_SERVER_TLS_CA_FILE:
                "/builds/ocenkamobi/om-helper-ext.tmp/CI_SERVER_TLS_CA_FILE",
            DOCKER_PORT_2376_TCP_PORT: "2376",
            DOCKER_ENV_FF_USE_NATIVE_STEPS: "false",
            DOCKER_ENV_FF_USE_GIT_BUNDLE_URIS: "true",
            CI_PROJECT_PATH_SLUG: "ocenkamobi-om-helper-ext",
            CI_COMMIT_BEFORE_SHA: "ef81eeec3faf818546461ad37089628f48d763b9",
            CI_CONFIG_PATH: ".gitlab-ci.yml",
            CI_PROJECT_URL: "https://gitlab.com/ocenkamobi/om-helper-ext",
            npm_command: "run",
            YC_KEY: "YCAJEbewi-Gm7XPkqsoEbEra5",
            CI_PROJECT_NAMESPACE_SLUG: "ocenkamobi",
            TZ: "Etc/GMT-3",
            CI_COMMIT_MESSAGE: `bump version to 4.39.0
`,
            DOCKER_ENV_FF_TIMESTAMPS: "false",
            DOCKER_ENV_CI_PROJECT_DIR: "/builds/ocenkamobi/om-helper-ext",
            DOCKER_ENV_CI_PROJECT_PATH: "ocenkamobi/om-helper-ext",
            DOCKER_PORT_2376_TCP_PROTO: "tcp",
            GITLAB_USER_ID: "8568393",
            DOCKER_ENV_CI_PROJECT_NAMESPACE: "ocenkamobi",
            DOCKER_ENV_FF_SET_PERMISSIONS_BEFORE_CLEANUP: "true",
            CI_DEPENDENCY_PROXY_GROUP_IMAGE_PREFIX:
                "gitlab.com:443/ocenkamobi/dependency_proxy/containers",
            DOCKER_PORT: "tcp://172.17.0.2:2375",
            CI_PAGES_HOSTNAME: "ocenkamobi.gitlab.io",
            CI_COMMIT_USER_LOGIN: "",
            FF_ENABLE_BASH_EXIT_CODE_CHECK: "false",
            DOCKER_ENV_CI_COMMIT_TIMESTAMP: "2026-10-06T18:15:16+04:00",
            DOCKER_ENV_FF_PRINT_POD_EVENTS: "false",
            CI_JOB_NAME: "pack_prod",
            CI_JOB_STATUS: "running",
            DOCKER_ENV_CI_NODE_TOTAL: "1",
            CI_SERVER_SHELL_SSH_PORT: "22",
            PROD_ENV_FILE: "/builds/ocenkamobi/om-helper-ext.tmp/PROD_ENV_FILE",
            DOCKER_ENV_CI_SERVER_NAME: "GitLab",
            DOCKER_ENV_CI_CONFIG_REF_URI:
                "gitlab.com/ocenkamobi/om-helper-ext//.gitlab-ci.yml@refs/heads/master",
            DOCKER_ENV_DOCKER_BUILDX_VERSION: "0.24.0",
            DOCKER_ENV_DOCKER_COMPOSE_VERSION: "2.36.1",
            INIT_CWD: "/builds/ocenkamobi/om-helper-ext",
            EDITOR: "vi",
            ENV: "production",
            EXTENSION_CLICK_RATE_LIMIT: "1000",
            BUGSNAG_API_KEY: "02626c99cb46b6554bfbf689795853e8",
            NOTIFICATION_DURATION_MS: "2000",
            CONSUMER_API_ENDPOINT: "https://db.ocenka.mobi/api/collector",
            LATEST_VERSION_TXT_URL:
                "https://storage.yandexcloud.net/om-public/site/om-helper-ext-version.txt",
        };
    });
var Se = x((Ga, Kt) => {
    "use strict";
    a();
    var js = "2.0.0",
        qs = Number.MAX_SAFE_INTEGER || 9007199254740991,
        Qs = 16,
        Xs = 250,
        zs = [
            "major",
            "premajor",
            "minor",
            "preminor",
            "patch",
            "prepatch",
            "prerelease",
        ];
    Kt.exports = {
        MAX_LENGTH: 256,
        MAX_SAFE_COMPONENT_LENGTH: Qs,
        MAX_SAFE_BUILD_LENGTH: Xs,
        MAX_SAFE_INTEGER: qs,
        RELEASE_TYPES: zs,
        SEMVER_SPEC_VERSION: js,
        FLAG_INCLUDE_PRERELEASE: 1,
        FLAG_LOOSE: 2,
    };
});
var de = x(($a, kt) => {
    "use strict";
    a();
    var Js =
        typeof process == "object" &&
        T &&
        T.NODE_DEBUG &&
        /\bsemver\b/i.test(T.NODE_DEBUG)
            ? (...e) => console.error("SEMVER", ...e)
            : () => {};
    kt.exports = Js;
});
var ue = x((se, Wt) => {
    "use strict";
    a();
    var {
            MAX_SAFE_COMPONENT_LENGTH: $e,
            MAX_SAFE_BUILD_LENGTH: Zs,
            MAX_LENGTH: en,
        } = Se(),
        tn = de();
    se = Wt.exports = {};
    var rn = (se.re = []),
        sn = (se.safeRe = []),
        I = (se.src = []),
        nn = (se.safeSrc = []),
        N = (se.t = {}),
        on = 0,
        Ke = "[a-zA-Z0-9-]",
        an = [
            ["\\s", 1],
            ["\\d", en],
            [Ke, Zs],
        ],
        En = (e) => {
            for (let [t, r] of an)
                e = e
                    .split(`${t}*`)
                    .join(`${t}{0,${r}}`)
                    .split(`${t}+`)
                    .join(`${t}{1,${r}}`);
            return e;
        },
        V = (e, t, r) => {
            let i = En(t),
                s = on++;
            (tn(e, s, t),
                (N[e] = s),
                (I[s] = t),
                (nn[s] = i),
                (rn[s] = new RegExp(t, r ? "g" : void 0)),
                (sn[s] = new RegExp(i, r ? "g" : void 0)));
        };
    V("NUMERICIDENTIFIER", "0|[1-9]\\d*");
    V("NUMERICIDENTIFIERLOOSE", "\\d+");
    V("NONNUMERICIDENTIFIER", `\\d*[a-zA-Z-]${Ke}*`);
    V(
        "MAINVERSION",
        `(${I[N.NUMERICIDENTIFIER]})\\.(${I[N.NUMERICIDENTIFIER]})\\.(${I[N.NUMERICIDENTIFIER]})`,
    );
    V(
        "MAINVERSIONLOOSE",
        `(${I[N.NUMERICIDENTIFIERLOOSE]})\\.(${I[N.NUMERICIDENTIFIERLOOSE]})\\.(${I[N.NUMERICIDENTIFIERLOOSE]})`,
    );
    V(
        "PRERELEASEIDENTIFIER",
        `(?:${I[N.NONNUMERICIDENTIFIER]}|${I[N.NUMERICIDENTIFIER]})`,
    );
    V(
        "PRERELEASEIDENTIFIERLOOSE",
        `(?:${I[N.NONNUMERICIDENTIFIER]}|${I[N.NUMERICIDENTIFIERLOOSE]})`,
    );
    V(
        "PRERELEASE",
        `(?:-(${I[N.PRERELEASEIDENTIFIER]}(?:\\.${I[N.PRERELEASEIDENTIFIER]})*))`,
    );
    V(
        "PRERELEASELOOSE",
        `(?:-?(${I[N.PRERELEASEIDENTIFIERLOOSE]}(?:\\.${I[N.PRERELEASEIDENTIFIERLOOSE]})*))`,
    );
    V("BUILDIDENTIFIER", `${Ke}+`);
    V(
        "BUILD",
        `(?:\\+(${I[N.BUILDIDENTIFIER]}(?:\\.${I[N.BUILDIDENTIFIER]})*))`,
    );
    V("FULLPLAIN", `v?${I[N.MAINVERSION]}${I[N.PRERELEASE]}?${I[N.BUILD]}?`);
    V("FULL", `^${I[N.FULLPLAIN]}$`);
    V(
        "LOOSEPLAIN",
        `[v=\\s]*${I[N.MAINVERSIONLOOSE]}${I[N.PRERELEASELOOSE]}?${I[N.BUILD]}?`,
    );
    V("LOOSE", `^${I[N.LOOSEPLAIN]}$`);
    V("GTLT", "((?:<|>)?=?)");
    V("XRANGEIDENTIFIERLOOSE", `${I[N.NUMERICIDENTIFIERLOOSE]}|x|X|\\*`);
    V("XRANGEIDENTIFIER", `${I[N.NUMERICIDENTIFIER]}|x|X|\\*`);
    V(
        "XRANGEPLAIN",
        `[v=\\s]*(${I[N.XRANGEIDENTIFIER]})(?:\\.(${I[N.XRANGEIDENTIFIER]})(?:\\.(${I[N.XRANGEIDENTIFIER]})(?:${I[N.PRERELEASE]})?${I[N.BUILD]}?)?)?`,
    );
    V(
        "XRANGEPLAINLOOSE",
        `[v=\\s]*(${I[N.XRANGEIDENTIFIERLOOSE]})(?:\\.(${I[N.XRANGEIDENTIFIERLOOSE]})(?:\\.(${I[N.XRANGEIDENTIFIERLOOSE]})(?:${I[N.PRERELEASELOOSE]})?${I[N.BUILD]}?)?)?`,
    );
    V("XRANGE", `^${I[N.GTLT]}\\s*${I[N.XRANGEPLAIN]}$`);
    V("XRANGELOOSE", `^${I[N.GTLT]}\\s*${I[N.XRANGEPLAINLOOSE]}$`);
    V(
        "COERCEPLAIN",
        `(^|[^\\d])(\\d{1,${$e}})(?:\\.(\\d{1,${$e}}))?(?:\\.(\\d{1,${$e}}))?`,
    );
    V("COERCE", `${I[N.COERCEPLAIN]}(?:$|[^\\d])`);
    V(
        "COERCEFULL",
        I[N.COERCEPLAIN] +
            `(?:${I[N.PRERELEASE]})?(?:${I[N.BUILD]})?(?:$|[^\\d])`,
    );
    V("COERCERTL", I[N.COERCE], !0);
    V("COERCERTLFULL", I[N.COERCEFULL], !0);
    V("LONETILDE", "(?:~>?)");
    V("TILDETRIM", `(\\s*)${I[N.LONETILDE]}\\s+`, !0);
    se.tildeTrimReplace = "$1~";
    V("TILDE", `^${I[N.LONETILDE]}${I[N.XRANGEPLAIN]}$`);
    V("TILDELOOSE", `^${I[N.LONETILDE]}${I[N.XRANGEPLAINLOOSE]}$`);
    V("LONECARET", "(?:\\^)");
    V("CARETTRIM", `(\\s*)${I[N.LONECARET]}\\s+`, !0);
    se.caretTrimReplace = "$1^";
    V("CARET", `^${I[N.LONECARET]}${I[N.XRANGEPLAIN]}$`);
    V("CARETLOOSE", `^${I[N.LONECARET]}${I[N.XRANGEPLAINLOOSE]}$`);
    V("COMPARATORLOOSE", `^${I[N.GTLT]}\\s*(${I[N.LOOSEPLAIN]})$|^$`);
    V("COMPARATOR", `^${I[N.GTLT]}\\s*(${I[N.FULLPLAIN]})$|^$`);
    V(
        "COMPARATORTRIM",
        `(\\s*)${I[N.GTLT]}\\s*(${I[N.LOOSEPLAIN]}|${I[N.XRANGEPLAIN]})`,
        !0,
    );
    se.comparatorTrimReplace = "$1$2$3";
    V(
        "HYPHENRANGE",
        `^\\s*(${I[N.XRANGEPLAIN]})\\s+-\\s+(${I[N.XRANGEPLAIN]})\\s*$`,
    );
    V(
        "HYPHENRANGELOOSE",
        `^\\s*(${I[N.XRANGEPLAINLOOSE]})\\s+-\\s+(${I[N.XRANGEPLAINLOOSE]})\\s*$`,
    );
    V("STAR", "(<|>)?=?\\s*\\*");
    V("GTE0", "^\\s*>=\\s*0\\.0\\.0\\s*$");
    V("GTE0PRE", "^\\s*>=\\s*0\\.0\\.0-0\\s*$");
});
var Ne = x((Wa, Ht) => {
    "use strict";
    a();
    var _n = Object.freeze({ loose: !0 }),
        un = Object.freeze({}),
        cn = (e) => (e ? (typeof e != "object" ? _n : e) : un);
    Ht.exports = cn;
});
var ke = x((Ya, qt) => {
    "use strict";
    a();
    var Yt = /^[0-9]+$/,
        jt = (e, t) => {
            if (typeof e == "number" && typeof t == "number")
                return e === t ? 0 : e < t ? -1 : 1;
            let r = Yt.test(e),
                i = Yt.test(t);
            return (
                r && i && ((e = +e), (t = +t)),
                e === t ? 0 : r && !i ? -1 : i && !r ? 1 : e < t ? -1 : 1
            );
        },
        ln = (e, t) => jt(t, e);
    qt.exports = { compareIdentifiers: jt, rcompareIdentifiers: ln };
});
var W = x((qa, Xt) => {
    "use strict";
    a();
    var Ce = de(),
        { MAX_LENGTH: Qt, MAX_SAFE_INTEGER: Pe } = Se(),
        { safeRe: Le, t: De } = ue(),
        pn = Ne(),
        { compareIdentifiers: We } = ke(),
        He = class e {
            constructor(t, r) {
                if (((r = pn(r)), t instanceof e)) {
                    if (
                        t.loose === !!r.loose &&
                        t.includePrerelease === !!r.includePrerelease
                    )
                        return t;
                    t = t.version;
                } else if (typeof t != "string")
                    throw new TypeError(
                        `Invalid version. Must be a string. Got type "${typeof t}".`,
                    );
                if (t.length > Qt)
                    throw new TypeError(
                        `version is longer than ${Qt} characters`,
                    );
                (Ce("SemVer", t, r),
                    (this.options = r),
                    (this.loose = !!r.loose),
                    (this.includePrerelease = !!r.includePrerelease));
                let i = t.trim().match(r.loose ? Le[De.LOOSE] : Le[De.FULL]);
                if (!i) throw new TypeError(`Invalid Version: ${t}`);
                if (
                    ((this.raw = t),
                    (this.major = +i[1]),
                    (this.minor = +i[2]),
                    (this.patch = +i[3]),
                    this.major > Pe || this.major < 0)
                )
                    throw new TypeError("Invalid major version");
                if (this.minor > Pe || this.minor < 0)
                    throw new TypeError("Invalid minor version");
                if (this.patch > Pe || this.patch < 0)
                    throw new TypeError("Invalid patch version");
                (i[4]
                    ? (this.prerelease = i[4].split(".").map((s) => {
                          if (/^[0-9]+$/.test(s)) {
                              let o = +s;
                              if (o >= 0 && o < Pe) return o;
                          }
                          return s;
                      }))
                    : (this.prerelease = []),
                    (this.build = i[5] ? i[5].split(".") : []),
                    this.format());
            }
            format() {
                return (
                    (this.version = `${this.major}.${this.minor}.${this.patch}`),
                    this.prerelease.length &&
                        (this.version += `-${this.prerelease.join(".")}`),
                    this.version
                );
            }
            toString() {
                return this.version;
            }
            compare(t) {
                if (
                    (Ce("SemVer.compare", this.version, this.options, t),
                    !(t instanceof e))
                ) {
                    if (typeof t == "string" && t === this.version) return 0;
                    t = new e(t, this.options);
                }
                return t.version === this.version
                    ? 0
                    : this.compareMain(t) || this.comparePre(t);
            }
            compareMain(t) {
                return (
                    t instanceof e || (t = new e(t, this.options)),
                    this.major < t.major
                        ? -1
                        : this.major > t.major
                          ? 1
                          : this.minor < t.minor
                            ? -1
                            : this.minor > t.minor
                              ? 1
                              : this.patch < t.patch
                                ? -1
                                : this.patch > t.patch
                                  ? 1
                                  : 0
                );
            }
            comparePre(t) {
                if (
                    (t instanceof e || (t = new e(t, this.options)),
                    this.prerelease.length && !t.prerelease.length)
                )
                    return -1;
                if (!this.prerelease.length && t.prerelease.length) return 1;
                if (!this.prerelease.length && !t.prerelease.length) return 0;
                let r = 0;
                do {
                    let i = this.prerelease[r],
                        s = t.prerelease[r];
                    if (
                        (Ce("prerelease compare", r, i, s),
                        i === void 0 && s === void 0)
                    )
                        return 0;
                    if (s === void 0) return 1;
                    if (i === void 0) return -1;
                    if (i === s) continue;
                    return We(i, s);
                } while (++r);
            }
            compareBuild(t) {
                t instanceof e || (t = new e(t, this.options));
                let r = 0;
                do {
                    let i = this.build[r],
                        s = t.build[r];
                    if (
                        (Ce("build compare", r, i, s),
                        i === void 0 && s === void 0)
                    )
                        return 0;
                    if (s === void 0) return 1;
                    if (i === void 0) return -1;
                    if (i === s) continue;
                    return We(i, s);
                } while (++r);
            }
            inc(t, r, i) {
                if (t.startsWith("pre")) {
                    if (!r && i === !1)
                        throw new Error(
                            "invalid increment argument: identifier is empty",
                        );
                    if (r) {
                        let s = `-${r}`.match(
                            this.options.loose
                                ? Le[De.PRERELEASELOOSE]
                                : Le[De.PRERELEASE],
                        );
                        if (!s || s[1] !== r)
                            throw new Error(`invalid identifier: ${r}`);
                    }
                }
                switch (t) {
                    case "premajor":
                        ((this.prerelease.length = 0),
                            (this.patch = 0),
                            (this.minor = 0),
                            this.major++,
                            this.inc("pre", r, i));
                        break;
                    case "preminor":
                        ((this.prerelease.length = 0),
                            (this.patch = 0),
                            this.minor++,
                            this.inc("pre", r, i));
                        break;
                    case "prepatch":
                        ((this.prerelease.length = 0),
                            this.inc("patch", r, i),
                            this.inc("pre", r, i));
                        break;
                    case "prerelease":
                        (this.prerelease.length === 0 &&
                            this.inc("patch", r, i),
                            this.inc("pre", r, i));
                        break;
                    case "release":
                        if (this.prerelease.length === 0)
                            throw new Error(
                                `version ${this.raw} is not a prerelease`,
                            );
                        this.prerelease.length = 0;
                        break;
                    case "major":
                        ((this.minor !== 0 ||
                            this.patch !== 0 ||
                            this.prerelease.length === 0) &&
                            this.major++,
                            (this.minor = 0),
                            (this.patch = 0),
                            (this.prerelease = []));
                        break;
                    case "minor":
                        ((this.patch !== 0 || this.prerelease.length === 0) &&
                            this.minor++,
                            (this.patch = 0),
                            (this.prerelease = []));
                        break;
                    case "patch":
                        (this.prerelease.length === 0 && this.patch++,
                            (this.prerelease = []));
                        break;
                    case "pre": {
                        let s = Number(i) ? 1 : 0;
                        if (this.prerelease.length === 0) this.prerelease = [s];
                        else {
                            let o = this.prerelease.length;
                            for (; --o >= 0;)
                                typeof this.prerelease[o] == "number" &&
                                    (this.prerelease[o]++, (o = -2));
                            if (o === -1) {
                                if (r === this.prerelease.join(".") && i === !1)
                                    throw new Error(
                                        "invalid increment argument: identifier already exists",
                                    );
                                this.prerelease.push(s);
                            }
                        }
                        if (r) {
                            let o = [r, s];
                            (i === !1 && (o = [r]),
                                We(this.prerelease[0], r) === 0
                                    ? isNaN(this.prerelease[1]) &&
                                      (this.prerelease = o)
                                    : (this.prerelease = o));
                        }
                        break;
                    }
                    default:
                        throw new Error(`invalid increment argument: ${t}`);
                }
                return (
                    (this.raw = this.format()),
                    this.build.length &&
                        (this.raw += `+${this.build.join(".")}`),
                    this
                );
            }
        };
    Xt.exports = He;
});
var ae = x((Xa, Jt) => {
    "use strict";
    a();
    var zt = W(),
        fn = (e, t, r = !1) => {
            if (e instanceof zt) return e;
            try {
                return new zt(e, t);
            } catch (i) {
                if (!r) return null;
                throw i;
            }
        };
    Jt.exports = fn;
});
var er = x((Ja, Zt) => {
    "use strict";
    a();
    var Rn = ae(),
        Sn = (e, t) => {
            let r = Rn(e, t);
            return r ? r.version : null;
        };
    Zt.exports = Sn;
});
var rr = x((eE, tr) => {
    "use strict";
    a();
    var dn = ae(),
        hn = (e, t) => {
            let r = dn(e.trim().replace(/^[=v]+/, ""), t);
            return r ? r.version : null;
        };
    tr.exports = hn;
});
var or = x((rE, nr) => {
    "use strict";
    a();
    var sr = W(),
        Tn = (e, t, r, i, s) => {
            typeof r == "string" && ((s = i), (i = r), (r = void 0));
            try {
                return new sr(e instanceof sr ? e.version : e, r).inc(t, i, s)
                    .version;
            } catch {
                return null;
            }
        };
    nr.exports = Tn;
});
var Er = x((nE, ar) => {
    "use strict";
    a();
    var ir = ae(),
        mn = (e, t) => {
            let r = ir(e, null, !0),
                i = ir(t, null, !0),
                s = r.compare(i);
            if (s === 0) return null;
            let o = s > 0,
                n = o ? r : i,
                _ = o ? i : r,
                c = !!n.prerelease.length;
            if (!!_.prerelease.length && !c) {
                if (!_.patch && !_.minor) return "major";
                if (_.compareMain(n) === 0)
                    return _.minor && !_.patch ? "minor" : "patch";
            }
            let p = c ? "pre" : "";
            return r.major !== i.major
                ? p + "major"
                : r.minor !== i.minor
                  ? p + "minor"
                  : r.patch !== i.patch
                    ? p + "patch"
                    : "prerelease";
        };
    ar.exports = mn;
});
var ur = x((iE, _r) => {
    "use strict";
    a();
    var An = W(),
        On = (e, t) => new An(e, t).major;
    _r.exports = On;
});
var lr = x((EE, cr) => {
    "use strict";
    a();
    var gn = W(),
        In = (e, t) => new gn(e, t).minor;
    cr.exports = In;
});
var fr = x((uE, pr) => {
    "use strict";
    a();
    var Nn = W(),
        Cn = (e, t) => new Nn(e, t).patch;
    pr.exports = Cn;
});
var Sr = x((lE, Rr) => {
    "use strict";
    a();
    var Pn = ae(),
        Ln = (e, t) => {
            let r = Pn(e, t);
            return r && r.prerelease.length ? r.prerelease : null;
        };
    Rr.exports = Ln;
});
var ee = x((fE, hr) => {
    "use strict";
    a();
    var dr = W(),
        Dn = (e, t, r) => new dr(e, r).compare(new dr(t, r));
    hr.exports = Dn;
});
var mr = x((SE, Tr) => {
    "use strict";
    a();
    var yn = ee(),
        bn = (e, t, r) => yn(t, e, r);
    Tr.exports = bn;
});
var Or = x((hE, Ar) => {
    "use strict";
    a();
    var wn = ee(),
        Un = (e, t) => wn(e, t, !0);
    Ar.exports = Un;
});
var ye = x((mE, Ir) => {
    "use strict";
    a();
    var gr = W(),
        Mn = (e, t, r) => {
            let i = new gr(e, r),
                s = new gr(t, r);
            return i.compare(s) || i.compareBuild(s);
        };
    Ir.exports = Mn;
});
var Cr = x((OE, Nr) => {
    "use strict";
    a();
    var vn = ye(),
        xn = (e, t) => e.sort((r, i) => vn(r, i, t));
    Nr.exports = xn;
});
var Lr = x((IE, Pr) => {
    "use strict";
    a();
    var Fn = ye(),
        Vn = (e, t) => e.sort((r, i) => Fn(i, r, t));
    Pr.exports = Vn;
});
var he = x((CE, Dr) => {
    "use strict";
    a();
    var Gn = ee(),
        Bn = (e, t, r) => Gn(e, t, r) > 0;
    Dr.exports = Bn;
});
var be = x((LE, yr) => {
    "use strict";
    a();
    var $n = ee(),
        Kn = (e, t, r) => $n(e, t, r) < 0;
    yr.exports = Kn;
});
var Ye = x((yE, br) => {
    "use strict";
    a();
    var kn = ee(),
        Wn = (e, t, r) => kn(e, t, r) === 0;
    br.exports = Wn;
});
var je = x((wE, wr) => {
    "use strict";
    a();
    var Hn = ee(),
        Yn = (e, t, r) => Hn(e, t, r) !== 0;
    wr.exports = Yn;
});
var we = x((ME, Ur) => {
    "use strict";
    a();
    var jn = ee(),
        qn = (e, t, r) => jn(e, t, r) >= 0;
    Ur.exports = qn;
});
var Ue = x((xE, Mr) => {
    "use strict";
    a();
    var Qn = ee(),
        Xn = (e, t, r) => Qn(e, t, r) <= 0;
    Mr.exports = Xn;
});
var qe = x((VE, vr) => {
    "use strict";
    a();
    var zn = Ye(),
        Jn = je(),
        Zn = he(),
        eo = we(),
        to = be(),
        ro = Ue(),
        so = (e, t, r, i) => {
            switch (t) {
                case "===":
                    return (
                        typeof e == "object" && (e = e.version),
                        typeof r == "object" && (r = r.version),
                        e === r
                    );
                case "!==":
                    return (
                        typeof e == "object" && (e = e.version),
                        typeof r == "object" && (r = r.version),
                        e !== r
                    );
                case "":
                case "=":
                case "==":
                    return zn(e, r, i);
                case "!=":
                    return Jn(e, r, i);
                case ">":
                    return Zn(e, r, i);
                case ">=":
                    return eo(e, r, i);
                case "<":
                    return to(e, r, i);
                case "<=":
                    return ro(e, r, i);
                default:
                    throw new TypeError(`Invalid operator: ${t}`);
            }
        };
    vr.exports = so;
});
var Fr = x((BE, xr) => {
    "use strict";
    a();
    var no = W(),
        oo = ae(),
        { safeRe: Me, t: ve } = ue(),
        io = (e, t) => {
            if (e instanceof no) return e;
            if ((typeof e == "number" && (e = String(e)), typeof e != "string"))
                return null;
            t = t || {};
            let r = null;
            if (!t.rtl)
                r = e.match(
                    t.includePrerelease ? Me[ve.COERCEFULL] : Me[ve.COERCE],
                );
            else {
                let c = t.includePrerelease
                        ? Me[ve.COERCERTLFULL]
                        : Me[ve.COERCERTL],
                    E;
                for (
                    ;
                    (E = c.exec(e)) &&
                    (!r || r.index + r[0].length !== e.length);
                )
                    ((!r || E.index + E[0].length !== r.index + r[0].length) &&
                        (r = E),
                        (c.lastIndex = E.index + E[1].length + E[2].length));
                c.lastIndex = -1;
            }
            if (r === null) return null;
            let i = r[2],
                s = r[3] || "0",
                o = r[4] || "0",
                n = t.includePrerelease && r[5] ? `-${r[5]}` : "",
                _ = t.includePrerelease && r[6] ? `+${r[6]}` : "";
            return oo(`${i}.${s}.${o}${n}${_}`, t);
        };
    xr.exports = io;
});
var Gr = x((KE, Vr) => {
    "use strict";
    a();
    var Qe = class {
        constructor() {
            ((this.max = 1e3), (this.map = new Map()));
        }
        get(t) {
            let r = this.map.get(t);
            if (r !== void 0)
                return (this.map.delete(t), this.map.set(t, r), r);
        }
        delete(t) {
            return this.map.delete(t);
        }
        set(t, r) {
            if (!this.delete(t) && r !== void 0) {
                if (this.map.size >= this.max) {
                    let s = this.map.keys().next().value;
                    this.delete(s);
                }
                this.map.set(t, r);
            }
            return this;
        }
    };
    Vr.exports = Qe;
});
var te = x((WE, kr) => {
    "use strict";
    a();
    var ao = /\s+/g,
        Xe = class e {
            constructor(t, r) {
                if (((r = _o(r)), t instanceof e))
                    return t.loose === !!r.loose &&
                        t.includePrerelease === !!r.includePrerelease
                        ? t
                        : new e(t.raw, r);
                if (t instanceof ze)
                    return (
                        (this.raw = t.value),
                        (this.set = [[t]]),
                        (this.formatted = void 0),
                        this
                    );
                if (
                    ((this.options = r),
                    (this.loose = !!r.loose),
                    (this.includePrerelease = !!r.includePrerelease),
                    (this.raw = t.trim().replace(ao, " ")),
                    (this.set = this.raw
                        .split("||")
                        .map((i) => this.parseRange(i.trim()))
                        .filter((i) => i.length)),
                    !this.set.length)
                )
                    throw new TypeError(`Invalid SemVer Range: ${this.raw}`);
                if (this.set.length > 1) {
                    let i = this.set[0];
                    if (
                        ((this.set = this.set.filter((s) => !$r(s[0]))),
                        this.set.length === 0)
                    )
                        this.set = [i];
                    else if (this.set.length > 1) {
                        for (let s of this.set)
                            if (s.length === 1 && So(s[0])) {
                                this.set = [s];
                                break;
                            }
                    }
                }
                this.formatted = void 0;
            }
            get range() {
                if (this.formatted === void 0) {
                    this.formatted = "";
                    for (let t = 0; t < this.set.length; t++) {
                        t > 0 && (this.formatted += "||");
                        let r = this.set[t];
                        for (let i = 0; i < r.length; i++)
                            (i > 0 && (this.formatted += " "),
                                (this.formatted += r[i].toString().trim()));
                    }
                }
                return this.formatted;
            }
            format() {
                return this.range;
            }
            toString() {
                return this.range;
            }
            parseRange(t) {
                let i =
                        ((this.options.includePrerelease && fo) |
                            (this.options.loose && Ro)) +
                        ":" +
                        t,
                    s = Br.get(i);
                if (s) return s;
                let o = this.options.loose,
                    n = o ? j[H.HYPHENRANGELOOSE] : j[H.HYPHENRANGE];
                ((t = t.replace(n, Po(this.options.includePrerelease))),
                    k("hyphen replace", t),
                    (t = t.replace(j[H.COMPARATORTRIM], co)),
                    k("comparator trim", t),
                    (t = t.replace(j[H.TILDETRIM], lo)),
                    k("tilde trim", t),
                    (t = t.replace(j[H.CARETTRIM], po)),
                    k("caret trim", t));
                let _ = t
                    .split(" ")
                    .map((u) => ho(u, this.options))
                    .join(" ")
                    .split(/\s+/)
                    .map((u) => Co(u, this.options));
                (o &&
                    (_ = _.filter(
                        (u) => (
                            k("loose invalid filter", u, this.options),
                            !!u.match(j[H.COMPARATORLOOSE])
                        ),
                    )),
                    k("range list", _));
                let c = new Map(),
                    E = _.map((u) => new ze(u, this.options));
                for (let u of E) {
                    if ($r(u)) return [u];
                    c.set(u.value, u);
                }
                c.size > 1 && c.has("") && c.delete("");
                let p = [...c.values()];
                return (Br.set(i, p), p);
            }
            intersects(t, r) {
                if (!(t instanceof e))
                    throw new TypeError("a Range is required");
                return this.set.some(
                    (i) =>
                        Kr(i, r) &&
                        t.set.some(
                            (s) =>
                                Kr(s, r) &&
                                i.every((o) =>
                                    s.every((n) => o.intersects(n, r)),
                                ),
                        ),
                );
            }
            test(t) {
                if (!t) return !1;
                if (typeof t == "string")
                    try {
                        t = new uo(t, this.options);
                    } catch {
                        return !1;
                    }
                for (let r = 0; r < this.set.length; r++)
                    if (Lo(this.set[r], t, this.options)) return !0;
                return !1;
            }
        };
    kr.exports = Xe;
    var Eo = Gr(),
        Br = new Eo(),
        _o = Ne(),
        ze = Te(),
        k = de(),
        uo = W(),
        {
            safeRe: j,
            t: H,
            comparatorTrimReplace: co,
            tildeTrimReplace: lo,
            caretTrimReplace: po,
        } = ue(),
        { FLAG_INCLUDE_PRERELEASE: fo, FLAG_LOOSE: Ro } = Se(),
        $r = (e) => e.value === "<0.0.0-0",
        So = (e) => e.value === "",
        Kr = (e, t) => {
            let r = !0,
                i = e.slice(),
                s = i.pop();
            for (; r && i.length;)
                ((r = i.every((o) => s.intersects(o, t))), (s = i.pop()));
            return r;
        },
        ho = (e, t) => (
            (e = e.replace(j[H.BUILD], "")),
            k("comp", e, t),
            (e = Ao(e, t)),
            k("caret", e),
            (e = To(e, t)),
            k("tildes", e),
            (e = go(e, t)),
            k("xrange", e),
            (e = No(e, t)),
            k("stars", e),
            e
        ),
        q = (e) => !e || e.toLowerCase() === "x" || e === "*",
        To = (e, t) =>
            e
                .trim()
                .split(/\s+/)
                .map((r) => mo(r, t))
                .join(" "),
        mo = (e, t) => {
            let r = t.loose ? j[H.TILDELOOSE] : j[H.TILDE];
            return e.replace(r, (i, s, o, n, _) => {
                k("tilde", e, i, s, o, n, _);
                let c;
                return (
                    q(s)
                        ? (c = "")
                        : q(o)
                          ? (c = `>=${s}.0.0 <${+s + 1}.0.0-0`)
                          : q(n)
                            ? (c = `>=${s}.${o}.0 <${s}.${+o + 1}.0-0`)
                            : _
                              ? (k("replaceTilde pr", _),
                                (c = `>=${s}.${o}.${n}-${_} <${s}.${+o + 1}.0-0`))
                              : (c = `>=${s}.${o}.${n} <${s}.${+o + 1}.0-0`),
                    k("tilde return", c),
                    c
                );
            });
        },
        Ao = (e, t) =>
            e
                .trim()
                .split(/\s+/)
                .map((r) => Oo(r, t))
                .join(" "),
        Oo = (e, t) => {
            k("caret", e, t);
            let r = t.loose ? j[H.CARETLOOSE] : j[H.CARET],
                i = t.includePrerelease ? "-0" : "";
            return e.replace(r, (s, o, n, _, c) => {
                k("caret", e, s, o, n, _, c);
                let E;
                return (
                    q(o)
                        ? (E = "")
                        : q(n)
                          ? (E = `>=${o}.0.0${i} <${+o + 1}.0.0-0`)
                          : q(_)
                            ? o === "0"
                                ? (E = `>=${o}.${n}.0${i} <${o}.${+n + 1}.0-0`)
                                : (E = `>=${o}.${n}.0${i} <${+o + 1}.0.0-0`)
                            : c
                              ? (k("replaceCaret pr", c),
                                o === "0"
                                    ? n === "0"
                                        ? (E = `>=${o}.${n}.${_}-${c} <${o}.${n}.${+_ + 1}-0`)
                                        : (E = `>=${o}.${n}.${_}-${c} <${o}.${+n + 1}.0-0`)
                                    : (E = `>=${o}.${n}.${_}-${c} <${+o + 1}.0.0-0`))
                              : (k("no pr"),
                                o === "0"
                                    ? n === "0"
                                        ? (E = `>=${o}.${n}.${_}${i} <${o}.${n}.${+_ + 1}-0`)
                                        : (E = `>=${o}.${n}.${_}${i} <${o}.${+n + 1}.0-0`)
                                    : (E = `>=${o}.${n}.${_} <${+o + 1}.0.0-0`)),
                    k("caret return", E),
                    E
                );
            });
        },
        go = (e, t) => (
            k("replaceXRanges", e, t),
            e
                .split(/\s+/)
                .map((r) => Io(r, t))
                .join(" ")
        ),
        Io = (e, t) => {
            e = e.trim();
            let r = t.loose ? j[H.XRANGELOOSE] : j[H.XRANGE];
            return e.replace(r, (i, s, o, n, _, c) => {
                k("xRange", e, i, s, o, n, _, c);
                let E = q(o),
                    p = E || q(n),
                    u = p || q(_),
                    S = u;
                return (
                    s === "=" && S && (s = ""),
                    (c = t.includePrerelease ? "-0" : ""),
                    E
                        ? s === ">" || s === "<"
                            ? (i = "<0.0.0-0")
                            : (i = "*")
                        : s && S
                          ? (p && (n = 0),
                            (_ = 0),
                            s === ">"
                                ? ((s = ">="),
                                  p
                                      ? ((o = +o + 1), (n = 0), (_ = 0))
                                      : ((n = +n + 1), (_ = 0)))
                                : s === "<=" &&
                                  ((s = "<"), p ? (o = +o + 1) : (n = +n + 1)),
                            s === "<" && (c = "-0"),
                            (i = `${s + o}.${n}.${_}${c}`))
                          : p
                            ? (i = `>=${o}.0.0${c} <${+o + 1}.0.0-0`)
                            : u &&
                              (i = `>=${o}.${n}.0${c} <${o}.${+n + 1}.0-0`),
                    k("xRange return", i),
                    i
                );
            });
        },
        No = (e, t) => (
            k("replaceStars", e, t),
            e.trim().replace(j[H.STAR], "")
        ),
        Co = (e, t) => (
            k("replaceGTE0", e, t),
            e.trim().replace(j[t.includePrerelease ? H.GTE0PRE : H.GTE0], "")
        ),
        Po = (e) => (t, r, i, s, o, n, _, c, E, p, u, S) => (
            q(i)
                ? (r = "")
                : q(s)
                  ? (r = `>=${i}.0.0${e ? "-0" : ""}`)
                  : q(o)
                    ? (r = `>=${i}.${s}.0${e ? "-0" : ""}`)
                    : n
                      ? (r = `>=${r}`)
                      : (r = `>=${r}${e ? "-0" : ""}`),
            q(E)
                ? (c = "")
                : q(p)
                  ? (c = `<${+E + 1}.0.0-0`)
                  : q(u)
                    ? (c = `<${E}.${+p + 1}.0-0`)
                    : S
                      ? (c = `<=${E}.${p}.${u}-${S}`)
                      : e
                        ? (c = `<${E}.${p}.${+u + 1}-0`)
                        : (c = `<=${c}`),
            `${r} ${c}`.trim()
        ),
        Lo = (e, t, r) => {
            for (let i = 0; i < e.length; i++) if (!e[i].test(t)) return !1;
            if (t.prerelease.length && !r.includePrerelease) {
                for (let i = 0; i < e.length; i++)
                    if (
                        (k(e[i].semver),
                        e[i].semver !== ze.ANY &&
                            e[i].semver.prerelease.length > 0)
                    ) {
                        let s = e[i].semver;
                        if (
                            s.major === t.major &&
                            s.minor === t.minor &&
                            s.patch === t.patch
                        )
                            return !0;
                    }
                return !1;
            }
            return !0;
        };
});
var Te = x((YE, Qr) => {
    "use strict";
    a();
    var me = Symbol("SemVer ANY"),
        et = class e {
            static get ANY() {
                return me;
            }
            constructor(t, r) {
                if (((r = Wr(r)), t instanceof e)) {
                    if (t.loose === !!r.loose) return t;
                    t = t.value;
                }
                ((t = t.trim().split(/\s+/).join(" ")),
                    Ze("comparator", t, r),
                    (this.options = r),
                    (this.loose = !!r.loose),
                    this.parse(t),
                    this.semver === me
                        ? (this.value = "")
                        : (this.value = this.operator + this.semver.version),
                    Ze("comp", this));
            }
            parse(t) {
                let r = this.options.loose
                        ? Hr[Yr.COMPARATORLOOSE]
                        : Hr[Yr.COMPARATOR],
                    i = t.match(r);
                if (!i) throw new TypeError(`Invalid comparator: ${t}`);
                ((this.operator = i[1] !== void 0 ? i[1] : ""),
                    this.operator === "=" && (this.operator = ""),
                    i[2]
                        ? (this.semver = new jr(i[2], this.options.loose))
                        : (this.semver = me));
            }
            toString() {
                return this.value;
            }
            test(t) {
                if (
                    (Ze("Comparator.test", t, this.options.loose),
                    this.semver === me || t === me)
                )
                    return !0;
                if (typeof t == "string")
                    try {
                        t = new jr(t, this.options);
                    } catch {
                        return !1;
                    }
                return Je(t, this.operator, this.semver, this.options);
            }
            intersects(t, r) {
                if (!(t instanceof e))
                    throw new TypeError("a Comparator is required");
                return this.operator === ""
                    ? this.value === ""
                        ? !0
                        : new qr(t.value, r).test(this.value)
                    : t.operator === ""
                      ? t.value === ""
                          ? !0
                          : new qr(this.value, r).test(t.semver)
                      : ((r = Wr(r)),
                        (r.includePrerelease &&
                            (this.value === "<0.0.0-0" ||
                                t.value === "<0.0.0-0")) ||
                        (!r.includePrerelease &&
                            (this.value.startsWith("<0.0.0") ||
                                t.value.startsWith("<0.0.0")))
                            ? !1
                            : !!(
                                  (this.operator.startsWith(">") &&
                                      t.operator.startsWith(">")) ||
                                  (this.operator.startsWith("<") &&
                                      t.operator.startsWith("<")) ||
                                  (this.semver.version === t.semver.version &&
                                      this.operator.includes("=") &&
                                      t.operator.includes("=")) ||
                                  (Je(this.semver, "<", t.semver, r) &&
                                      this.operator.startsWith(">") &&
                                      t.operator.startsWith("<")) ||
                                  (Je(this.semver, ">", t.semver, r) &&
                                      this.operator.startsWith("<") &&
                                      t.operator.startsWith(">"))
                              ));
            }
        };
    Qr.exports = et;
    var Wr = Ne(),
        { safeRe: Hr, t: Yr } = ue(),
        Je = qe(),
        Ze = de(),
        jr = W(),
        qr = te();
});
var Ae = x((qE, Xr) => {
    "use strict";
    a();
    var Do = te(),
        yo = (e, t, r) => {
            try {
                t = new Do(t, r);
            } catch {
                return !1;
            }
            return t.test(e);
        };
    Xr.exports = yo;
});
var Jr = x((XE, zr) => {
    "use strict";
    a();
    var bo = te(),
        wo = (e, t) =>
            new bo(e, t).set.map((r) =>
                r
                    .map((i) => i.value)
                    .join(" ")
                    .trim()
                    .split(" "),
            );
    zr.exports = wo;
});
var es = x((JE, Zr) => {
    "use strict";
    a();
    var Uo = W(),
        Mo = te(),
        vo = (e, t, r) => {
            let i = null,
                s = null,
                o = null;
            try {
                o = new Mo(t, r);
            } catch {
                return null;
            }
            return (
                e.forEach((n) => {
                    o.test(n) &&
                        (!i || s.compare(n) === -1) &&
                        ((i = n), (s = new Uo(i, r)));
                }),
                i
            );
        };
    Zr.exports = vo;
});
var rs = x((e_, ts) => {
    "use strict";
    a();
    var xo = W(),
        Fo = te(),
        Vo = (e, t, r) => {
            let i = null,
                s = null,
                o = null;
            try {
                o = new Fo(t, r);
            } catch {
                return null;
            }
            return (
                e.forEach((n) => {
                    o.test(n) &&
                        (!i || s.compare(n) === 1) &&
                        ((i = n), (s = new xo(i, r)));
                }),
                i
            );
        };
    ts.exports = Vo;
});
var os = x((r_, ns) => {
    "use strict";
    a();
    var tt = W(),
        Go = te(),
        ss = he(),
        Bo = (e, t) => {
            e = new Go(e, t);
            let r = new tt("0.0.0");
            if (e.test(r) || ((r = new tt("0.0.0-0")), e.test(r))) return r;
            r = null;
            for (let i = 0; i < e.set.length; ++i) {
                let s = e.set[i],
                    o = null;
                (s.forEach((n) => {
                    let _ = new tt(n.semver.version);
                    switch (n.operator) {
                        case ">":
                            (_.prerelease.length === 0
                                ? _.patch++
                                : _.prerelease.push(0),
                                (_.raw = _.format()));
                        case "":
                        case ">=":
                            (!o || ss(_, o)) && (o = _);
                            break;
                        case "<":
                        case "<=":
                            break;
                        default:
                            throw new Error(
                                `Unexpected operation: ${n.operator}`,
                            );
                    }
                }),
                    o && (!r || ss(r, o)) && (r = o));
            }
            return r && e.test(r) ? r : null;
        };
    ns.exports = Bo;
});
var as = x((n_, is) => {
    "use strict";
    a();
    var $o = te(),
        Ko = (e, t) => {
            try {
                return new $o(e, t).range || "*";
            } catch {
                return null;
            }
        };
    is.exports = Ko;
});
var xe = x((i_, cs) => {
    "use strict";
    a();
    var ko = W(),
        us = Te(),
        { ANY: Wo } = us,
        Ho = te(),
        Yo = Ae(),
        Es = he(),
        _s = be(),
        jo = Ue(),
        qo = we(),
        Qo = (e, t, r, i) => {
            ((e = new ko(e, i)), (t = new Ho(t, i)));
            let s, o, n, _, c;
            switch (r) {
                case ">":
                    ((s = Es), (o = jo), (n = _s), (_ = ">"), (c = ">="));
                    break;
                case "<":
                    ((s = _s), (o = qo), (n = Es), (_ = "<"), (c = "<="));
                    break;
                default:
                    throw new TypeError(
                        'Must provide a hilo val of "<" or ">"',
                    );
            }
            if (Yo(e, t, i)) return !1;
            for (let E = 0; E < t.set.length; ++E) {
                let p = t.set[E],
                    u = null,
                    S = null;
                if (
                    (p.forEach((f) => {
                        (f.semver === Wo && (f = new us(">=0.0.0")),
                            (u = u || f),
                            (S = S || f),
                            s(f.semver, u.semver, i)
                                ? (u = f)
                                : n(f.semver, S.semver, i) && (S = f));
                    }),
                    u.operator === _ ||
                        u.operator === c ||
                        ((!S.operator || S.operator === _) && o(e, S.semver)))
                )
                    return !1;
                if (S.operator === c && n(e, S.semver)) return !1;
            }
            return !0;
        };
    cs.exports = Qo;
});
var ps = x((E_, ls) => {
    "use strict";
    a();
    var Xo = xe(),
        zo = (e, t, r) => Xo(e, t, ">", r);
    ls.exports = zo;
});
var Rs = x((u_, fs) => {
    "use strict";
    a();
    var Jo = xe(),
        Zo = (e, t, r) => Jo(e, t, "<", r);
    fs.exports = Zo;
});
var hs = x((l_, ds) => {
    "use strict";
    a();
    var Ss = te(),
        ei = (e, t, r) => (
            (e = new Ss(e, r)),
            (t = new Ss(t, r)),
            e.intersects(t, r)
        );
    ds.exports = ei;
});
var ms = x((f_, Ts) => {
    "use strict";
    a();
    var ti = Ae(),
        ri = ee();
    Ts.exports = (e, t, r) => {
        let i = [],
            s = null,
            o = null,
            n = e.sort((p, u) => ri(p, u, r));
        for (let p of n)
            ti(p, t, r)
                ? ((o = p), s || (s = p))
                : (o && i.push([s, o]), (o = null), (s = null));
        s && i.push([s, null]);
        let _ = [];
        for (let [p, u] of i)
            p === u
                ? _.push(p)
                : !u && p === n[0]
                  ? _.push("*")
                  : u
                    ? p === n[0]
                        ? _.push(`<=${u}`)
                        : _.push(`${p} - ${u}`)
                    : _.push(`>=${p}`);
        let c = _.join(" || "),
            E = typeof t.raw == "string" ? t.raw : String(t);
        return c.length < E.length ? c : t;
    };
});
var Cs = x((S_, Ns) => {
    "use strict";
    a();
    var As = te(),
        st = Te(),
        { ANY: rt } = st,
        Oe = Ae(),
        nt = ee(),
        si = (e, t, r = {}) => {
            if (e === t) return !0;
            ((e = new As(e, r)), (t = new As(t, r)));
            let i = !1;
            e: for (let s of e.set) {
                for (let o of t.set) {
                    let n = oi(s, o, r);
                    if (((i = i || n !== null), n)) continue e;
                }
                if (i) return !1;
            }
            return !0;
        },
        ni = [new st(">=0.0.0-0")],
        Os = [new st(">=0.0.0")],
        oi = (e, t, r) => {
            if (e === t) return !0;
            if (e.length === 1 && e[0].semver === rt) {
                if (t.length === 1 && t[0].semver === rt) return !0;
                r.includePrerelease ? (e = ni) : (e = Os);
            }
            if (t.length === 1 && t[0].semver === rt) {
                if (r.includePrerelease) return !0;
                t = Os;
            }
            let i = new Set(),
                s,
                o;
            for (let f of e)
                f.operator === ">" || f.operator === ">="
                    ? (s = gs(s, f, r))
                    : f.operator === "<" || f.operator === "<="
                      ? (o = Is(o, f, r))
                      : i.add(f.semver);
            if (i.size > 1) return null;
            let n;
            if (s && o) {
                if (((n = nt(s.semver, o.semver, r)), n > 0)) return null;
                if (n === 0 && (s.operator !== ">=" || o.operator !== "<="))
                    return null;
            }
            for (let f of i) {
                if ((s && !Oe(f, String(s), r)) || (o && !Oe(f, String(o), r)))
                    return null;
                for (let P of t) if (!Oe(f, String(P), r)) return !1;
                return !0;
            }
            let _,
                c,
                E,
                p,
                u =
                    o && !r.includePrerelease && o.semver.prerelease.length
                        ? o.semver
                        : !1,
                S =
                    s && !r.includePrerelease && s.semver.prerelease.length
                        ? s.semver
                        : !1;
            u &&
                u.prerelease.length === 1 &&
                o.operator === "<" &&
                u.prerelease[0] === 0 &&
                (u = !1);
            for (let f of t) {
                if (
                    ((p = p || f.operator === ">" || f.operator === ">="),
                    (E = E || f.operator === "<" || f.operator === "<="),
                    s)
                ) {
                    if (
                        (S &&
                            f.semver.prerelease &&
                            f.semver.prerelease.length &&
                            f.semver.major === S.major &&
                            f.semver.minor === S.minor &&
                            f.semver.patch === S.patch &&
                            (S = !1),
                        f.operator === ">" || f.operator === ">=")
                    ) {
                        if (((_ = gs(s, f, r)), _ === f && _ !== s)) return !1;
                    } else if (
                        s.operator === ">=" &&
                        !Oe(s.semver, String(f), r)
                    )
                        return !1;
                }
                if (o) {
                    if (
                        (u &&
                            f.semver.prerelease &&
                            f.semver.prerelease.length &&
                            f.semver.major === u.major &&
                            f.semver.minor === u.minor &&
                            f.semver.patch === u.patch &&
                            (u = !1),
                        f.operator === "<" || f.operator === "<=")
                    ) {
                        if (((c = Is(o, f, r)), c === f && c !== o)) return !1;
                    } else if (
                        o.operator === "<=" &&
                        !Oe(o.semver, String(f), r)
                    )
                        return !1;
                }
                if (!f.operator && (o || s) && n !== 0) return !1;
            }
            return !(
                (s && E && !o && n !== 0) ||
                (o && p && !s && n !== 0) ||
                S ||
                u
            );
        },
        gs = (e, t, r) => {
            if (!e) return t;
            let i = nt(e.semver, t.semver, r);
            return i > 0
                ? e
                : i < 0 || (t.operator === ">" && e.operator === ">=")
                  ? t
                  : e;
        },
        Is = (e, t, r) => {
            if (!e) return t;
            let i = nt(e.semver, t.semver, r);
            return i < 0
                ? e
                : i > 0 || (t.operator === "<" && e.operator === "<=")
                  ? t
                  : e;
        };
    Ns.exports = si;
});
var ys = x((h_, Ds) => {
    "use strict";
    a();
    var ot = ue(),
        Ps = Se(),
        ii = W(),
        Ls = ke(),
        ai = ae(),
        Ei = er(),
        _i = rr(),
        ui = or(),
        ci = Er(),
        li = ur(),
        pi = lr(),
        fi = fr(),
        Ri = Sr(),
        Si = ee(),
        di = mr(),
        hi = Or(),
        Ti = ye(),
        mi = Cr(),
        Ai = Lr(),
        Oi = he(),
        gi = be(),
        Ii = Ye(),
        Ni = je(),
        Ci = we(),
        Pi = Ue(),
        Li = qe(),
        Di = Fr(),
        yi = Te(),
        bi = te(),
        wi = Ae(),
        Ui = Jr(),
        Mi = es(),
        vi = rs(),
        xi = os(),
        Fi = as(),
        Vi = xe(),
        Gi = ps(),
        Bi = Rs(),
        $i = hs(),
        Ki = ms(),
        ki = Cs();
    Ds.exports = {
        parse: ai,
        valid: Ei,
        clean: _i,
        inc: ui,
        diff: ci,
        major: li,
        minor: pi,
        patch: fi,
        prerelease: Ri,
        compare: Si,
        rcompare: di,
        compareLoose: hi,
        compareBuild: Ti,
        sort: mi,
        rsort: Ai,
        gt: Oi,
        lt: gi,
        eq: Ii,
        neq: Ni,
        gte: Ci,
        lte: Pi,
        cmp: Li,
        coerce: Di,
        Comparator: yi,
        Range: bi,
        satisfies: wi,
        toComparators: Ui,
        maxSatisfying: Mi,
        minSatisfying: vi,
        minVersion: xi,
        validRange: Fi,
        outside: Vi,
        gtr: Gi,
        ltr: Bi,
        intersects: $i,
        simplifyRange: Ki,
        subset: ki,
        SemVer: ii,
        re: ot.re,
        src: ot.src,
        tokens: ot.t,
        SEMVER_SPEC_VERSION: Ps.SEMVER_SPEC_VERSION,
        RELEASE_TYPES: Ps.RELEASE_TYPES,
        compareIdentifiers: Ls.compareIdentifiers,
        rcompareIdentifiers: Ls.rcompareIdentifiers,
    };
});
var Us = x((Ve, at) => {
    a();
    (function (t, r) {
        typeof Ve == "object" && typeof at == "object"
            ? (at.exports = r())
            : typeof define == "function" && define.amd
              ? define([], r)
              : typeof Ve == "object"
                ? (Ve.Bugsnag = r())
                : (t.Bugsnag = r());
    })(self, () =>
        (() => {
            var e = {
                    11: (s) => {
                        class o {
                            constructor(_, c, E, p = new Date()) {
                                ((this.type = E),
                                    (this.message = _),
                                    (this.metadata = c),
                                    (this.timestamp = p));
                            }
                            toJSON() {
                                return {
                                    type: this.type,
                                    name: this.message,
                                    timestamp: this.timestamp,
                                    metaData: this.metadata,
                                };
                            }
                        }
                        s.exports = o;
                    },
                    953: (s, o, n) => {
                        let _ = n(510),
                            c = n(750),
                            E = n(11),
                            p = n(743),
                            u = n(964),
                            S = n(566),
                            f = n(58),
                            P = n(611),
                            A = n(929),
                            m = n(795),
                            l = n(698),
                            d = n(987),
                            g = n(100),
                            C = n(377),
                            { add: y, clear: v, merge: B } = n(908),
                            K = () => {};
                        class Y {
                            constructor(R, O = _.schema, L = [], F) {
                                ((this._notifier = F),
                                    (this._config = {}),
                                    (this._schema = O),
                                    (this._delivery = {
                                        sendSession: K,
                                        sendEvent: K,
                                    }),
                                    (this._logger = {
                                        debug: K,
                                        info: K,
                                        warn: K,
                                        error: K,
                                    }),
                                    (this._plugins = {}),
                                    (this._breadcrumbs = []),
                                    (this._session = null),
                                    (this._metadata = {}),
                                    (this._featuresIndex = {}),
                                    (this._features = []),
                                    (this._context = void 0),
                                    (this._user = {}),
                                    (this._cbs = {
                                        e: [],
                                        s: [],
                                        sp: [],
                                        b: [],
                                    }),
                                    (this.Client = Y),
                                    (this.Event = c),
                                    (this.Breadcrumb = E),
                                    (this.Session = p),
                                    (this._config = this._configure(R, L)),
                                    u(L.concat(this._config.plugins), (G) => {
                                        G && this._loadPlugin(G);
                                    }),
                                    (this._depth = 1));
                                let U = this,
                                    $ = this.notify;
                                this.notify = function () {
                                    return $.apply(U, arguments);
                                };
                            }
                            addMetadata(R, O, L) {
                                return d.add(this._metadata, R, O, L);
                            }
                            getMetadata(R, O) {
                                return d.get(this._metadata, R, O);
                            }
                            clearMetadata(R, O) {
                                return d.clear(this._metadata, R, O);
                            }
                            addFeatureFlag(R, O = null) {
                                y(this._features, this._featuresIndex, R, O);
                            }
                            addFeatureFlags(R) {
                                B(this._features, R, this._featuresIndex);
                            }
                            clearFeatureFlag(R) {
                                v(this._features, this._featuresIndex, R);
                            }
                            clearFeatureFlags() {
                                ((this._features = []),
                                    (this._featuresIndex = {}));
                            }
                            getContext() {
                                return this._context;
                            }
                            setContext(R) {
                                this._context = R;
                            }
                            _configure(R, O) {
                                let L = P(
                                        O,
                                        ($, G) =>
                                            G && G.configSchema
                                                ? m({}, $, G.configSchema)
                                                : $,
                                        this._schema,
                                    ),
                                    { errors: F, config: U } = P(
                                        A(L),
                                        ($, G) => {
                                            let z = L[G].defaultValue(R[G]);
                                            return (
                                                R[G] !== void 0
                                                    ? L[G].validate(R[G])
                                                        ? L[G]
                                                              .allowPartialObject
                                                            ? ($.config[G] = m(
                                                                  z,
                                                                  R[G],
                                                              ))
                                                            : ($.config[G] =
                                                                  R[G])
                                                        : (($.errors[G] =
                                                              L[G].message),
                                                          ($.config[G] = z))
                                                    : ($.config[G] = z),
                                                $
                                            );
                                        },
                                        { errors: {}, config: {} },
                                    );
                                if (L.apiKey) {
                                    if (!U.apiKey)
                                        throw new Error(
                                            "No Bugsnag API Key set",
                                        );
                                    /^[0-9a-f]{32}$/i.test(U.apiKey) ||
                                        (F.apiKey =
                                            "should be a string of 32 hexadecimal characters");
                                }
                                return (
                                    (this._metadata = m({}, U.metadata)),
                                    B(
                                        this._features,
                                        U.featureFlags,
                                        this._featuresIndex,
                                    ),
                                    (this._user = m({}, U.user)),
                                    (this._context = U.context),
                                    U.logger && (this._logger = U.logger),
                                    U.onError &&
                                        (this._cbs.e = this._cbs.e.concat(
                                            U.onError,
                                        )),
                                    U.onBreadcrumb &&
                                        (this._cbs.b = this._cbs.b.concat(
                                            U.onBreadcrumb,
                                        )),
                                    U.onSession &&
                                        (this._cbs.s = this._cbs.s.concat(
                                            U.onSession,
                                        )),
                                    A(F).length && this._logger.warn(ie(F, R)),
                                    U
                                );
                            }
                            getUser() {
                                return this._user;
                            }
                            setUser(R, O, L) {
                                this._user = { id: R, email: O, name: L };
                            }
                            _loadPlugin(R) {
                                let O = R.load(this);
                                return (
                                    R.name &&
                                        (this._plugins[`~${R.name}~`] = O),
                                    this
                                );
                            }
                            getPlugin(R) {
                                return this._plugins[`~${R}~`];
                            }
                            _setDelivery(R) {
                                this._delivery = R(this);
                            }
                            startSession() {
                                let R = new p();
                                return (
                                    (R.app.releaseStage =
                                        this._config.releaseStage),
                                    (R.app.version = this._config.appVersion),
                                    (R.app.type = this._config.appType),
                                    (R._user = m({}, this._user)),
                                    g(this._cbs.s, R, "onSession", this._logger)
                                        ? (this._logger.debug(
                                              "Session not started due to onSession callback",
                                          ),
                                          this)
                                        : this._sessionDelegate.startSession(
                                              this,
                                              R,
                                          )
                                );
                            }
                            addOnError(R, O = !1) {
                                this._cbs.e[O ? "unshift" : "push"](R);
                            }
                            removeOnError(R) {
                                this._cbs.e = f(this._cbs.e, (O) => O !== R);
                            }
                            _addOnSessionPayload(R) {
                                this._cbs.sp.push(R);
                            }
                            addOnSession(R) {
                                this._cbs.s.push(R);
                            }
                            removeOnSession(R) {
                                this._cbs.s = f(this._cbs.s, (O) => O !== R);
                            }
                            addOnBreadcrumb(R, O = !1) {
                                this._cbs.b[O ? "unshift" : "push"](R);
                            }
                            removeOnBreadcrumb(R) {
                                this._cbs.b = f(this._cbs.b, (O) => O !== R);
                            }
                            pauseSession() {
                                return this._sessionDelegate.pauseSession(this);
                            }
                            resumeSession() {
                                return this._sessionDelegate.resumeSession(
                                    this,
                                );
                            }
                            leaveBreadcrumb(R, O, L) {
                                if (
                                    ((R = typeof R == "string" ? R : ""),
                                    (L =
                                        typeof L == "string" && S(C, L)
                                            ? L
                                            : "manual"),
                                    (O =
                                        typeof O == "object" && O !== null
                                            ? O
                                            : {}),
                                    !R)
                                )
                                    return;
                                let F = new E(R, O, L);
                                if (
                                    g(
                                        this._cbs.b,
                                        F,
                                        "onBreadcrumb",
                                        this._logger,
                                    )
                                ) {
                                    this._logger.debug(
                                        "Breadcrumb not attached due to onBreadcrumb callback",
                                    );
                                    return;
                                }
                                (this._breadcrumbs.push(F),
                                    this._breadcrumbs.length >
                                        this._config.maxBreadcrumbs &&
                                        (this._breadcrumbs =
                                            this._breadcrumbs.slice(
                                                this._breadcrumbs.length -
                                                    this._config.maxBreadcrumbs,
                                            )));
                            }
                            _isBreadcrumbTypeEnabled(R) {
                                let O = this._config.enabledBreadcrumbTypes;
                                return O === null || S(O, R);
                            }
                            notify(R, O, L = K) {
                                let F = c.create(
                                    R,
                                    !0,
                                    void 0,
                                    "notify()",
                                    this._depth + 1,
                                    this._logger,
                                );
                                this._notify(F, O, L);
                            }
                            _notify(R, O, L = K) {
                                if (
                                    ((R.app = m({}, R.app, {
                                        releaseStage: this._config.releaseStage,
                                        version: this._config.appVersion,
                                        type: this._config.appType,
                                    })),
                                    (R.context = R.context || this._context),
                                    (R._metadata = m(
                                        {},
                                        R._metadata,
                                        this._metadata,
                                    )),
                                    (R._user = m({}, R._user, this._user)),
                                    (R.breadcrumbs = this._breadcrumbs.slice()),
                                    B(
                                        R._features,
                                        this._features,
                                        R._featuresIndex,
                                    ),
                                    this._config.enabledReleaseStages !==
                                        null &&
                                        !S(
                                            this._config.enabledReleaseStages,
                                            this._config.releaseStage,
                                        ))
                                )
                                    return (
                                        this._logger.warn(
                                            "Event not sent due to releaseStage/enabledReleaseStages configuration",
                                        ),
                                        L(null, R)
                                    );
                                let F = R.severity,
                                    U = (G) => {
                                        (this._logger.error(
                                            "Error occurred in onError callback, continuing anyway\u2026",
                                        ),
                                            this._logger.error(G));
                                    },
                                    $ = [].concat(this._cbs.e).concat(O);
                                l($, R, U, (G, z) => {
                                    if ((G && U(G), !z))
                                        return (
                                            this._logger.debug(
                                                "Event not sent due to onError callback",
                                            ),
                                            L(null, R)
                                        );
                                    (this._isBreadcrumbTypeEnabled("error") &&
                                        Y.prototype.leaveBreadcrumb.call(
                                            this,
                                            R.errors[0].errorClass,
                                            {
                                                errorClass:
                                                    R.errors[0].errorClass,
                                                errorMessage:
                                                    R.errors[0].errorMessage,
                                                severity: R.severity,
                                            },
                                            "error",
                                        ),
                                        F !== R.severity &&
                                            (R._handledState.severityReason = {
                                                type: "userCallbackSetSeverity",
                                            }),
                                        R.unhandled !==
                                            R._handledState.unhandled &&
                                            ((R._handledState.severityReason.unhandledOverridden =
                                                !0),
                                            (R._handledState.unhandled =
                                                R.unhandled)),
                                        this._session &&
                                            (this._session._track(R),
                                            (R._session = this._session)),
                                        this._delivery.sendEvent(
                                            {
                                                apiKey:
                                                    R.apiKey ||
                                                    this._config.apiKey,
                                                notifier: this._notifier,
                                                events: [R],
                                            },
                                            (Ie) => L(Ie, R),
                                        ));
                                });
                            }
                        }
                        let ie = (D, R) =>
                                new Error(`Invalid configuration
${u(A(D), (L) => `  - ${L} ${D[L]}, got ${b(R[L])}`).join(`

`)}`),
                            b = (D) => {
                                switch (typeof D) {
                                    case "string":
                                    case "number":
                                    case "object":
                                        return JSON.stringify(D);
                                    default:
                                        return String(D);
                                }
                            };
                        s.exports = Y;
                    },
                    510: (s, o, n) => {
                        let _ = n(58),
                            c = n(611),
                            E = n(929),
                            p = n(37),
                            u = n(566),
                            S = n(849),
                            f = n(937),
                            P = n(90),
                            A = n(377),
                            m = () => ({
                                unhandledExceptions: !0,
                                unhandledRejections: !0,
                            });
                        s.exports.schema = {
                            apiKey: {
                                defaultValue: () => null,
                                message: "is required",
                                validate: f,
                            },
                            appVersion: {
                                defaultValue: () => {},
                                message: "should be a string",
                                validate: (l) => l === void 0 || f(l),
                            },
                            appType: {
                                defaultValue: () => {},
                                message: "should be a string",
                                validate: (l) => l === void 0 || f(l),
                            },
                            autoDetectErrors: {
                                defaultValue: () => !0,
                                message: "should be true|false",
                                validate: (l) => l === !0 || l === !1,
                            },
                            enabledErrorTypes: {
                                defaultValue: () => m(),
                                message:
                                    "should be an object containing the flags { unhandledExceptions:true|false, unhandledRejections:true|false }",
                                allowPartialObject: !0,
                                validate: (l) => {
                                    if (typeof l != "object" || !l) return !1;
                                    let d = E(l),
                                        g = E(m());
                                    return !(
                                        _(d, (C) => u(g, C)).length <
                                            d.length ||
                                        _(E(l), (C) => typeof l[C] != "boolean")
                                            .length > 0
                                    );
                                },
                            },
                            onError: {
                                defaultValue: () => [],
                                message:
                                    "should be a function or array of functions",
                                validate: P,
                            },
                            onSession: {
                                defaultValue: () => [],
                                message:
                                    "should be a function or array of functions",
                                validate: P,
                            },
                            onBreadcrumb: {
                                defaultValue: () => [],
                                message:
                                    "should be a function or array of functions",
                                validate: P,
                            },
                            endpoints: {
                                defaultValue: () => ({
                                    notify: "https://notify.bugsnag.com",
                                    sessions: "https://sessions.bugsnag.com",
                                }),
                                message:
                                    "should be an object containing endpoint URLs { notify, sessions }",
                                validate: (l) =>
                                    l &&
                                    typeof l == "object" &&
                                    f(l.notify) &&
                                    f(l.sessions) &&
                                    _(
                                        E(l),
                                        (d) => !u(["notify", "sessions"], d),
                                    ).length === 0,
                            },
                            autoTrackSessions: {
                                defaultValue: (l) => !0,
                                message: "should be true|false",
                                validate: (l) => l === !0 || l === !1,
                            },
                            enabledReleaseStages: {
                                defaultValue: () => null,
                                message: "should be an array of strings",
                                validate: (l) =>
                                    l === null ||
                                    (p(l) &&
                                        _(l, (d) => typeof d == "string")
                                            .length === l.length),
                            },
                            releaseStage: {
                                defaultValue: () => "production",
                                message: "should be a string",
                                validate: (l) =>
                                    typeof l == "string" && l.length,
                            },
                            maxBreadcrumbs: {
                                defaultValue: () => 25,
                                message: "should be a number \u2264100",
                                validate: (l) => S(0, 100)(l),
                            },
                            enabledBreadcrumbTypes: {
                                defaultValue: () => A,
                                message: `should be null or a list of available breadcrumb types (${A.join(",")})`,
                                validate: (l) =>
                                    l === null ||
                                    (p(l) &&
                                        c(
                                            l,
                                            (d, g) => (d === !1 ? d : u(A, g)),
                                            !0,
                                        )),
                            },
                            context: {
                                defaultValue: () => {},
                                message: "should be a string",
                                validate: (l) =>
                                    l === void 0 || typeof l == "string",
                            },
                            user: {
                                defaultValue: () => ({}),
                                message:
                                    "should be an object with { id, email, name } properties",
                                validate: (l) =>
                                    l === null ||
                                    (l &&
                                        c(
                                            E(l),
                                            (d, g) =>
                                                d &&
                                                u(["id", "email", "name"], g),
                                            !0,
                                        )),
                            },
                            metadata: {
                                defaultValue: () => ({}),
                                message: "should be an object",
                                validate: (l) =>
                                    typeof l == "object" && l !== null,
                            },
                            logger: {
                                defaultValue: () => {},
                                message:
                                    "should be null or an object with methods { debug, info, warn, error }",
                                validate: (l) =>
                                    !l ||
                                    (l &&
                                        c(
                                            ["debug", "info", "warn", "error"],
                                            (d, g) =>
                                                d && typeof l[g] == "function",
                                            !0,
                                        )),
                            },
                            redactedKeys: {
                                defaultValue: () => ["password"],
                                message:
                                    "should be an array of strings|regexes",
                                validate: (l) =>
                                    p(l) &&
                                    l.length ===
                                        _(
                                            l,
                                            (d) =>
                                                typeof d == "string" ||
                                                (d &&
                                                    typeof d.test ==
                                                        "function"),
                                        ).length,
                            },
                            plugins: {
                                defaultValue: () => [],
                                message: "should be an array of plugin objects",
                                validate: (l) =>
                                    p(l) &&
                                    l.length ===
                                        _(
                                            l,
                                            (d) =>
                                                d &&
                                                typeof d == "object" &&
                                                typeof d.load == "function",
                                        ).length,
                            },
                            featureFlags: {
                                defaultValue: () => [],
                                message:
                                    'should be an array of objects that have a "name" property',
                                validate: (l) =>
                                    p(l) &&
                                    l.length ===
                                        _(
                                            l,
                                            (d) =>
                                                d &&
                                                typeof d == "object" &&
                                                typeof d.name == "string",
                                        ).length,
                            },
                        };
                    },
                    750: (s, o, n) => {
                        let _ = n(866),
                            c = n(346),
                            E = n(391),
                            p = n(964),
                            u = n(611),
                            S = n(58),
                            f = n(795),
                            P = n(987),
                            A = n(908),
                            m = n(473);
                        class l {
                            constructor(D, R, O = [], L = C(), F) {
                                ((this.apiKey = void 0),
                                    (this.context = void 0),
                                    (this.groupingHash = void 0),
                                    (this.originalError = F),
                                    (this._handledState = L),
                                    (this.severity =
                                        this._handledState.severity),
                                    (this.unhandled =
                                        this._handledState.unhandled),
                                    (this.app = {}),
                                    (this.device = {}),
                                    (this.request = {}),
                                    (this.breadcrumbs = []),
                                    (this.threads = []),
                                    (this._metadata = {}),
                                    (this._features = []),
                                    (this._featuresIndex = {}),
                                    (this._user = {}),
                                    (this._session = void 0),
                                    (this._correlation = void 0),
                                    (this.errors = [v(D, R, l.__type, O)]));
                            }
                            addMetadata(D, R, O) {
                                return P.add(this._metadata, D, R, O);
                            }
                            setTraceCorrelation(D, R) {
                                typeof D == "string" &&
                                    (this._correlation = {
                                        traceId: D,
                                        ...(typeof R == "string"
                                            ? { spanId: R }
                                            : {}),
                                    });
                            }
                            getMetadata(D, R) {
                                return P.get(this._metadata, D, R);
                            }
                            clearMetadata(D, R) {
                                return P.clear(this._metadata, D, R);
                            }
                            addFeatureFlag(D, R = null) {
                                A.add(
                                    this._features,
                                    this._featuresIndex,
                                    D,
                                    R,
                                );
                            }
                            addFeatureFlags(D) {
                                A.merge(this._features, D, this._featuresIndex);
                            }
                            getFeatureFlags() {
                                return A.toEventApi(this._features);
                            }
                            clearFeatureFlag(D) {
                                A.clear(this._features, this._featuresIndex, D);
                            }
                            clearFeatureFlags() {
                                ((this._features = []),
                                    (this._featuresIndex = {}));
                            }
                            getUser() {
                                return this._user;
                            }
                            setUser(D, R, O) {
                                this._user = { id: D, email: R, name: O };
                            }
                            toJSON() {
                                return {
                                    payloadVersion: "4",
                                    exceptions: p(this.errors, (D) =>
                                        f({}, D, { message: D.errorMessage }),
                                    ),
                                    severity: this.severity,
                                    unhandled: this._handledState.unhandled,
                                    severityReason:
                                        this._handledState.severityReason,
                                    app: this.app,
                                    device: this.device,
                                    request: this.request,
                                    breadcrumbs: this.breadcrumbs,
                                    context: this.context,
                                    groupingHash: this.groupingHash,
                                    metaData: this._metadata,
                                    user: this._user,
                                    session: this._session,
                                    featureFlags: this.getFeatureFlags(),
                                    correlation: this._correlation,
                                };
                            }
                        }
                        let d = (b) => {
                                let D = {
                                    file: b.fileName,
                                    method: g(b.functionName),
                                    lineNumber: b.lineNumber,
                                    columnNumber: b.columnNumber,
                                    code: void 0,
                                    inProject: void 0,
                                };
                                return (
                                    D.lineNumber > -1 &&
                                        !D.file &&
                                        !D.method &&
                                        (D.file = "global code"),
                                    D
                                );
                            },
                            g = (b) =>
                                /^global code$/i.test(b) ? "global code" : b,
                            C = () => ({
                                unhandled: !1,
                                severity: "warning",
                                severityReason: { type: "handledException" },
                            }),
                            y = (b) => (typeof b == "string" ? b : "");
                        function v(b, D, R, O) {
                            return {
                                errorClass: y(b),
                                errorMessage: y(D),
                                type: R,
                                stacktrace: u(
                                    O,
                                    (L, F) => {
                                        let U = d(F);
                                        try {
                                            return JSON.stringify(U) === "{}"
                                                ? L
                                                : L.concat(U);
                                        } catch {
                                            return L;
                                        }
                                    },
                                    [],
                                ),
                            };
                        }
                        function B(b) {
                            return b.cause ? [b, ...B(b.cause)] : [b];
                        }
                        ((l.getStacktrace = function (b, D, R) {
                            if (E(b)) return _.parse(b).slice(D);
                            try {
                                return S(
                                    c.backtrace(),
                                    (O) =>
                                        (O.functionName || "").indexOf(
                                            "StackGenerator$$",
                                        ) === -1,
                                ).slice(1 + R);
                            } catch {
                                return [];
                            }
                        }),
                            (l.create = function (b, D, R, O, L = 0, F) {
                                let [U, $] = Y(b, D, O, F),
                                    G;
                                try {
                                    let z = l.getStacktrace(
                                        U,
                                        $ > 0 ? 1 + $ + L : 0,
                                        1 + L,
                                    );
                                    G = new l(U.name, U.message, z, R, b);
                                } catch {
                                    G = new l(U.name, U.message, [], R, b);
                                }
                                if (
                                    (U.name === "InvalidError" &&
                                        G.addMetadata(
                                            `${O}`,
                                            "non-error parameter",
                                            K(b),
                                        ),
                                    U.cause)
                                ) {
                                    let z = B(U).slice(1),
                                        Ie = p(z, (le) => {
                                            let Vs =
                                                    m(le) && E(le)
                                                        ? _.parse(le)
                                                        : [],
                                                [Be] = Y(le, !0, "error cause");
                                            return (
                                                Be.name === "InvalidError" &&
                                                    G.addMetadata(
                                                        "error cause",
                                                        K(le),
                                                    ),
                                                v(
                                                    Be.name,
                                                    Be.message,
                                                    l.__type,
                                                    Vs,
                                                )
                                            );
                                        });
                                    G.errors.push(...Ie);
                                }
                                return G;
                            }));
                        let K = (b) =>
                                b === null
                                    ? "null"
                                    : b === void 0
                                      ? "undefined"
                                      : b,
                            Y = (b, D, R, O) => {
                                let L,
                                    F = 0,
                                    U = ($) => {
                                        let G =
                                            R === "error cause"
                                                ? "was"
                                                : "received";
                                        O &&
                                            O.warn(
                                                `${R} ${G} a non-error: "${$}"`,
                                            );
                                        let z = new Error(
                                            `${R} ${G} a non-error. See "${R}" tab for more detail.`,
                                        );
                                        return ((z.name = "InvalidError"), z);
                                    };
                                if (!D)
                                    m(b)
                                        ? (L = b)
                                        : ((L = U(typeof b)), (F += 2));
                                else
                                    switch (typeof b) {
                                        case "string":
                                        case "number":
                                        case "boolean":
                                            ((L = new Error(String(b))),
                                                (F += 1));
                                            break;
                                        case "function":
                                            ((L = U("function")), (F += 2));
                                            break;
                                        case "object":
                                            b !== null && m(b)
                                                ? (L = b)
                                                : b !== null && ie(b)
                                                  ? ((L = new Error(
                                                        b.message ||
                                                            b.errorMessage,
                                                    )),
                                                    (L.name =
                                                        b.name || b.errorClass),
                                                    (F += 1))
                                                  : ((L = U(
                                                        b === null
                                                            ? "null"
                                                            : "unsupported object",
                                                    )),
                                                    (F += 2));
                                            break;
                                        default:
                                            ((L = U("nothing")), (F += 2));
                                    }
                                if (!E(L))
                                    try {
                                        throw L;
                                    } catch ($) {
                                        E($) && ((L = $), (F = 1));
                                    }
                                return [L, F];
                            };
                        l.__type = "browserjs";
                        let ie = (b) =>
                            (typeof b.name == "string" ||
                                typeof b.errorClass == "string") &&
                            (typeof b.message == "string" ||
                                typeof b.errorMessage == "string");
                        s.exports = l;
                    },
                    994: (s) => {
                        s.exports = (o, n, _) => {
                            let c = 0,
                                E = () => {
                                    if (c >= o.length) return _(null, !0);
                                    n(o[c], (p, u) => {
                                        if (p) return _(p);
                                        if (u === !1) return _(null, !1);
                                        (c++, E());
                                    });
                                };
                            E();
                        };
                    },
                    377: (s) => {
                        s.exports = [
                            "navigation",
                            "request",
                            "process",
                            "log",
                            "user",
                            "state",
                            "error",
                            "manual",
                        ];
                    },
                    698: (s, o, n) => {
                        let _ = n(994);
                        s.exports = (c, E, p, u) => {
                            _(
                                c,
                                (f, P) => {
                                    if (typeof f != "function") return P(null);
                                    try {
                                        if (f.length !== 2) {
                                            let A = f(E);
                                            return A &&
                                                typeof A.then == "function"
                                                ? A.then(
                                                      (m) =>
                                                          setTimeout(() =>
                                                              P(null, m),
                                                          ),
                                                      (m) => {
                                                          setTimeout(
                                                              () => (
                                                                  p(m),
                                                                  P(null, !0)
                                                              ),
                                                          );
                                                      },
                                                  )
                                                : P(null, A);
                                        }
                                        f(E, (A, m) => {
                                            if (A) return (p(A), P(null));
                                            P(null, m);
                                        });
                                    } catch (A) {
                                        (p(A), P(null));
                                    }
                                },
                                u,
                            );
                        };
                    },
                    866: (s, o, n) => {
                        s.exports = n(247);
                    },
                    795: (s) => {
                        s.exports = function (o) {
                            for (var n = 1; n < arguments.length; n++) {
                                var _ = arguments[n];
                                for (var c in _)
                                    Object.prototype.hasOwnProperty.call(
                                        _,
                                        c,
                                    ) && (o[c] = _[c]);
                            }
                            return o;
                        };
                    },
                    58: (s, o, n) => {
                        let _ = n(611);
                        s.exports = (c, E) =>
                            _(
                                c,
                                (p, u, S, f) => (E(u, S, f) ? p.concat(u) : p),
                                [],
                            );
                    },
                    566: (s, o, n) => {
                        let _ = n(611);
                        s.exports = (c, E) =>
                            _(c, (p, u, S, f) => p === !0 || u === E, !1);
                    },
                    37: (s) => {
                        s.exports = (o) =>
                            Object.prototype.toString.call(o) ===
                            "[object Array]";
                    },
                    929: (s) => {
                        let o = !{ toString: null }.propertyIsEnumerable(
                                "toString",
                            ),
                            n = [
                                "toString",
                                "toLocaleString",
                                "valueOf",
                                "hasOwnProperty",
                                "isPrototypeOf",
                                "propertyIsEnumerable",
                                "constructor",
                            ];
                        s.exports = (_) => {
                            let c = [],
                                E;
                            for (E in _)
                                Object.prototype.hasOwnProperty.call(_, E) &&
                                    c.push(E);
                            if (!o) return c;
                            for (let p = 0, u = n.length; p < u; p++)
                                Object.prototype.hasOwnProperty.call(_, n[p]) &&
                                    c.push(n[p]);
                            return c;
                        };
                    },
                    964: (s, o, n) => {
                        let _ = n(611);
                        s.exports = (c, E) =>
                            _(c, (p, u, S, f) => p.concat(E(u, S, f)), []);
                    },
                    611: (s) => {
                        s.exports = (o, n, _) => {
                            let c = _;
                            for (let E = 0, p = o.length; E < p; E++)
                                c = n(c, o[E], E, o);
                            return c;
                        };
                    },
                    908: (s, o, n) => {
                        let _ = n(964),
                            c = n(58),
                            E = n(37),
                            p = n(575);
                        function u(A, m, l, d) {
                            if (typeof l != "string") return;
                            d === void 0
                                ? (d = null)
                                : d !== null &&
                                  typeof d != "string" &&
                                  (d = p(d));
                            let g = m[l];
                            if (typeof g == "number") {
                                A[g] = { name: l, variant: d };
                                return;
                            }
                            (A.push({ name: l, variant: d }),
                                (m[l] = A.length - 1));
                        }
                        function S(A, m, l) {
                            if (E(m)) {
                                for (let d = 0; d < m.length; ++d) {
                                    let g = m[d];
                                    g === null ||
                                        typeof g != "object" ||
                                        u(A, l, g.name, g.variant);
                                }
                                return A;
                            }
                        }
                        function f(A) {
                            return _(
                                c(A, Boolean),
                                ({ name: m, variant: l }) => {
                                    let d = { featureFlag: m };
                                    return (
                                        typeof l == "string" && (d.variant = l),
                                        d
                                    );
                                },
                            );
                        }
                        function P(A, m, l) {
                            let d = m[l];
                            typeof d == "number" &&
                                ((A[d] = null), delete m[l]);
                        }
                        s.exports = {
                            add: u,
                            clear: P,
                            merge: S,
                            toEventApi: f,
                        };
                    },
                    391: (s) => {
                        s.exports = (o) =>
                            !!o &&
                            (!!o.stack ||
                                !!o.stacktrace ||
                                !!o["opera#sourceloc"]) &&
                            typeof (
                                o.stack ||
                                o.stacktrace ||
                                o["opera#sourceloc"]
                            ) == "string" &&
                            o.stack !== `${o.name}: ${o.message}`;
                    },
                    473: (s, o, n) => {
                        s.exports = n(232);
                    },
                    599: (s, o, n) => {
                        let _ = n(575),
                            c = [
                                "events.[].metaData",
                                "events.[].breadcrumbs.[].metaData",
                                "events.[].request",
                            ];
                        ((s.exports.event = (E, p) => {
                            let u = _(E, null, null, {
                                redactedPaths: c,
                                redactedKeys: p,
                            });
                            return (
                                u.length > 1e6 &&
                                    ((E.events[0]._metadata = {
                                        notifier: `WARNING!
Serialized payload was ${u.length / 1e6}MB (limit = 1MB)
metadata was removed`,
                                    }),
                                    (u = _(E, null, null, {
                                        redactedPaths: c,
                                        redactedKeys: p,
                                    }))),
                                u
                            );
                        }),
                            (s.exports.session = (E, p) => _(E, null, null)));
                    },
                    987: (s, o, n) => {
                        let _ = n(795),
                            c = (u, S, f, P) => {
                                if (!S) return;
                                let A;
                                if (f === null) return p(u, S);
                                (typeof f == "object" && (A = f),
                                    typeof f == "string" && (A = { [f]: P }),
                                    A &&
                                        (S === "__proto__" ||
                                            S === "constructor" ||
                                            S === "prototype" ||
                                            (u[S] || (u[S] = {}),
                                            (u[S] = _({}, u[S], A)))));
                            },
                            E = (u, S, f) => {
                                if (typeof S == "string") {
                                    if (!f) return u[S];
                                    if (u[S]) return u[S][f];
                                }
                            },
                            p = (u, S, f) => {
                                if (typeof S == "string") {
                                    if (!f) {
                                        delete u[S];
                                        return;
                                    }
                                    S === "__proto__" ||
                                        S === "constructor" ||
                                        S === "prototype" ||
                                        (u[S] && delete u[S][f]);
                                }
                            };
                        s.exports = { add: c, get: E, clear: p };
                    },
                    100: (s) => {
                        s.exports = (o, n, _, c) => {
                            let E = !1,
                                p = o.slice();
                            for (; !E && p.length;)
                                try {
                                    E = p.pop()(n) === !1;
                                } catch (u) {
                                    (c.error(
                                        `Error occurred in ${_} callback, continuing anyway\u2026`,
                                    ),
                                        c.error(u));
                                }
                            return E;
                        };
                    },
                    849: (s) => {
                        s.exports =
                            (o = 1, n = 1 / 0) =>
                            (_) =>
                                typeof _ == "number" &&
                                parseInt("" + _, 10) === _ &&
                                _ >= o &&
                                _ <= n;
                    },
                    90: (s, o, n) => {
                        let _ = n(58),
                            c = n(37);
                        s.exports = (E) =>
                            typeof E == "function" ||
                            (c(E) &&
                                _(E, (p) => typeof p == "function").length ===
                                    E.length);
                    },
                    937: (s) => {
                        s.exports = (o) => typeof o == "string" && !!o.length;
                    },
                    277: (s, o, n) => {
                        var _ = n(42),
                            c = n(408),
                            E = 0,
                            p = 4,
                            u = 36,
                            S = Math.pow(u, p);
                        function f() {
                            return c(((Math.random() * S) << 0).toString(u), p);
                        }
                        function P() {
                            return ((E = E < S ? E : 0), E++, E - 1);
                        }
                        function A() {
                            var m = "c",
                                l = new Date().getTime().toString(u),
                                d = c(P().toString(u), p),
                                g = _(),
                                C = f() + f();
                            return m + l + d + g + C;
                        }
                        ((A.fingerprint = _), (s.exports = A));
                    },
                    42: (s, o, n) => {
                        var _ = n(408),
                            c = typeof window == "object" ? window : self,
                            E = 0;
                        for (var p in c)
                            Object.hasOwnProperty.call(c, p) && E++;
                        var u = navigator.mimeTypes
                                ? navigator.mimeTypes.length
                                : 0,
                            S = _(
                                (u + navigator.userAgent.length).toString(36) +
                                    E.toString(36),
                                4,
                            );
                        s.exports = function () {
                            return S;
                        };
                    },
                    408: (s) => {
                        s.exports = function (n, _) {
                            var c = "000000000" + n;
                            return c.substr(c.length - _);
                        };
                    },
                    575: (s) => {
                        s.exports = function (l, d, g, C) {
                            var y = C && C.redactedKeys ? C.redactedKeys : [],
                                v = C && C.redactedPaths ? C.redactedPaths : [];
                            return JSON.stringify(m(l, y, v), d, g);
                        };
                        var o = 20,
                            n = 25e3,
                            _ = 8,
                            c = "...";
                        function E(l) {
                            return (
                                l instanceof Error ||
                                /^\[object (Error|(Dom)?Exception)\]$/.test(
                                    Object.prototype.toString.call(l),
                                )
                            );
                        }
                        function p(l) {
                            return "[Throws: " + (l ? l.message : "?") + "]";
                        }
                        function u(l, d) {
                            for (var g = 0, C = l.length; g < C; g++)
                                if (l[g] === d) return !0;
                            return !1;
                        }
                        function S(l, d) {
                            for (var g = 0, C = l.length; g < C; g++)
                                if (d.indexOf(l[g]) === 0) return !0;
                            return !1;
                        }
                        function f(l, d) {
                            for (var g = 0, C = l.length; g < C; g++)
                                if (
                                    (typeof l[g] == "string" &&
                                        l[g].toLowerCase() ===
                                            d.toLowerCase()) ||
                                    (l[g] &&
                                        typeof l[g].test == "function" &&
                                        l[g].test(d))
                                )
                                    return !0;
                            return !1;
                        }
                        function P(l) {
                            return (
                                Object.prototype.toString.call(l) ===
                                "[object Array]"
                            );
                        }
                        function A(l, d) {
                            try {
                                return l[d];
                            } catch (g) {
                                return p(g);
                            }
                        }
                        function m(l, d, g) {
                            var C = [],
                                y = 0;
                            function v(B, K) {
                                function Y() {
                                    return K.length > _ && y > n;
                                }
                                if ((y++, K.length > o || Y())) return c;
                                if (B === null || typeof B != "object")
                                    return B;
                                if (u(C, B)) return "[Circular]";
                                if ((C.push(B), typeof B.toJSON == "function"))
                                    try {
                                        y--;
                                        var ie = v(B.toJSON(), K);
                                        return (C.pop(), ie);
                                    } catch ($) {
                                        return p($);
                                    }
                                var b = E(B);
                                if (b) {
                                    y--;
                                    var D = v(
                                        { name: B.name, message: B.message },
                                        K,
                                    );
                                    return (C.pop(), D);
                                }
                                if (P(B)) {
                                    for (
                                        var R = [], O = 0, L = B.length;
                                        O < L;
                                        O++
                                    ) {
                                        if (Y()) {
                                            R.push(c);
                                            break;
                                        }
                                        R.push(v(B[O], K.concat("[]")));
                                    }
                                    return (C.pop(), R);
                                }
                                var F = {};
                                try {
                                    for (var U in B)
                                        if (
                                            Object.prototype.hasOwnProperty.call(
                                                B,
                                                U,
                                            )
                                        ) {
                                            if (S(g, K.join(".")) && f(d, U)) {
                                                F[U] = "[REDACTED]";
                                                continue;
                                            }
                                            if (Y()) {
                                                F[U] = c;
                                                break;
                                            }
                                            F[U] = v(A(B, U), K.concat(U));
                                        }
                                } catch {}
                                return (C.pop(), F);
                            }
                            return v(l, []);
                        }
                    },
                    247: function (s, o, n) {
                        var _, c, E;
                        (function (p, u) {
                            "use strict";
                            ((c = [n(998)]),
                                (_ = u),
                                (E =
                                    typeof _ == "function" ? _.apply(o, c) : _),
                                E !== void 0 && (s.exports = E));
                        })(this, function (u) {
                            "use strict";
                            var S = /(^|@)\S+\:\d+/,
                                f = /^\s*at .*(\S+\:\d+|\(native\))/m,
                                P = /^(eval@)?(\[native code\])?$/;
                            return {
                                parse: function (m) {
                                    if (
                                        typeof m.stacktrace < "u" ||
                                        typeof m["opera#sourceloc"] < "u"
                                    )
                                        return this.parseOpera(m);
                                    if (m.stack && m.stack.match(f))
                                        return this.parseV8OrIE(m);
                                    if (m.stack) return this.parseFFOrSafari(m);
                                    throw new Error(
                                        "Cannot parse given Error object",
                                    );
                                },
                                extractLocation: function (m) {
                                    if (m.indexOf(":") === -1) return [m];
                                    var l = /(.+?)(?:\:(\d+))?(?:\:(\d+))?$/,
                                        d = l.exec(m.replace(/[\(\)]/g, ""));
                                    return [
                                        d[1],
                                        d[2] || void 0,
                                        d[3] || void 0,
                                    ];
                                },
                                parseV8OrIE: function (m) {
                                    var l = m.stack
                                        .split(
                                            `
`,
                                        )
                                        .filter(function (d) {
                                            return !!d.match(f);
                                        }, this);
                                    return l.map(function (d) {
                                        d.indexOf("(eval ") > -1 &&
                                            (d = d
                                                .replace(/eval code/g, "eval")
                                                .replace(
                                                    /(\(eval at [^\()]*)|(\)\,.*$)/g,
                                                    "",
                                                ));
                                        var g = d
                                                .replace(/^\s+/, "")
                                                .replace(/\(eval code/g, "("),
                                            C = g.match(
                                                / (\((.+):(\d+):(\d+)\)$)/,
                                            );
                                        g = C ? g.replace(C[0], "") : g;
                                        var y = g.split(/\s+/).slice(1),
                                            v = this.extractLocation(
                                                C ? C[1] : y.pop(),
                                            ),
                                            B = y.join(" ") || void 0,
                                            K =
                                                ["eval", "<anonymous>"].indexOf(
                                                    v[0],
                                                ) > -1
                                                    ? void 0
                                                    : v[0];
                                        return new u({
                                            functionName: B,
                                            fileName: K,
                                            lineNumber: v[1],
                                            columnNumber: v[2],
                                            source: d,
                                        });
                                    }, this);
                                },
                                parseFFOrSafari: function (m) {
                                    var l = m.stack
                                        .split(
                                            `
`,
                                        )
                                        .filter(function (d) {
                                            return !d.match(P);
                                        }, this);
                                    return l.map(function (d) {
                                        if (
                                            (d.indexOf(" > eval") > -1 &&
                                                (d = d.replace(
                                                    / line (\d+)(?: > eval line \d+)* > eval\:\d+\:\d+/g,
                                                    ":$1",
                                                )),
                                            d.indexOf("@") === -1 &&
                                                d.indexOf(":") === -1)
                                        )
                                            return new u({ functionName: d });
                                        var g = /((.*".+"[^@]*)?[^@]*)(?:@)/,
                                            C = d.match(g),
                                            y = C && C[1] ? C[1] : void 0,
                                            v = this.extractLocation(
                                                d.replace(g, ""),
                                            );
                                        return new u({
                                            functionName: y,
                                            fileName: v[0],
                                            lineNumber: v[1],
                                            columnNumber: v[2],
                                            source: d,
                                        });
                                    }, this);
                                },
                                parseOpera: function (m) {
                                    return !m.stacktrace ||
                                        (m.message.indexOf(`
`) > -1 &&
                                            m.message.split(`
`).length >
                                                m.stacktrace.split(`
`).length)
                                        ? this.parseOpera9(m)
                                        : m.stack
                                          ? this.parseOpera11(m)
                                          : this.parseOpera10(m);
                                },
                                parseOpera9: function (m) {
                                    for (
                                        var l =
                                                /Line (\d+).*script (?:in )?(\S+)/i,
                                            d = m.message.split(`
`),
                                            g = [],
                                            C = 2,
                                            y = d.length;
                                        C < y;
                                        C += 2
                                    ) {
                                        var v = l.exec(d[C]);
                                        v &&
                                            g.push(
                                                new u({
                                                    fileName: v[2],
                                                    lineNumber: v[1],
                                                    source: d[C],
                                                }),
                                            );
                                    }
                                    return g;
                                },
                                parseOpera10: function (m) {
                                    for (
                                        var l =
                                                /Line (\d+).*script (?:in )?(\S+)(?:: In function (\S+))?$/i,
                                            d = m.stacktrace.split(`
`),
                                            g = [],
                                            C = 0,
                                            y = d.length;
                                        C < y;
                                        C += 2
                                    ) {
                                        var v = l.exec(d[C]);
                                        v &&
                                            g.push(
                                                new u({
                                                    functionName:
                                                        v[3] || void 0,
                                                    fileName: v[2],
                                                    lineNumber: v[1],
                                                    source: d[C],
                                                }),
                                            );
                                    }
                                    return g;
                                },
                                parseOpera11: function (m) {
                                    var l = m.stack
                                        .split(
                                            `
`,
                                        )
                                        .filter(function (d) {
                                            return (
                                                !!d.match(S) &&
                                                !d.match(/^Error created at/)
                                            );
                                        }, this);
                                    return l.map(function (d) {
                                        var g = d.split("@"),
                                            C = this.extractLocation(g.pop()),
                                            y = g.shift() || "",
                                            v =
                                                y
                                                    .replace(
                                                        /<anonymous function(: (\w+))?>/,
                                                        "$2",
                                                    )
                                                    .replace(
                                                        /\([^\)]*\)/g,
                                                        "",
                                                    ) || void 0,
                                            B;
                                        y.match(/\(([^\)]*)\)/) &&
                                            (B = y.replace(
                                                /^[^\(]+\(([^\)]*)\)$/,
                                                "$1",
                                            ));
                                        var K =
                                            B === void 0 ||
                                            B === "[arguments not available]"
                                                ? void 0
                                                : B.split(",");
                                        return new u({
                                            functionName: v,
                                            args: K,
                                            fileName: C[0],
                                            lineNumber: C[1],
                                            columnNumber: C[2],
                                            source: d,
                                        });
                                    }, this);
                                },
                            };
                        });
                    },
                    232: (s) => {
                        s.exports = o;
                        function o(n) {
                            switch (Object.prototype.toString.call(n)) {
                                case "[object Error]":
                                    return !0;
                                case "[object Exception]":
                                    return !0;
                                case "[object DOMException]":
                                    return !0;
                                default:
                                    return n instanceof Error;
                            }
                        }
                    },
                    346: function (s, o, n) {
                        var _, c, E;
                        (function (p, u) {
                            "use strict";
                            ((c = [n(998)]),
                                (_ = u),
                                (E =
                                    typeof _ == "function" ? _.apply(o, c) : _),
                                E !== void 0 && (s.exports = E));
                        })(this, function (p) {
                            return {
                                backtrace: function (S) {
                                    var f = [],
                                        P = 10;
                                    typeof S == "object" &&
                                        typeof S.maxStackSize == "number" &&
                                        (P = S.maxStackSize);
                                    for (
                                        var A = arguments.callee;
                                        A && f.length < P && A.arguments;
                                    ) {
                                        for (
                                            var m = new Array(
                                                    A.arguments.length,
                                                ),
                                                l = 0;
                                            l < m.length;
                                            ++l
                                        )
                                            m[l] = A.arguments[l];
                                        /function(?:\s+([\w$]+))+\s*\(/.test(
                                            A.toString(),
                                        )
                                            ? f.push(
                                                  new p({
                                                      functionName:
                                                          RegExp.$1 || void 0,
                                                      args: m,
                                                  }),
                                              )
                                            : f.push(new p({ args: m }));
                                        try {
                                            A = A.caller;
                                        } catch {
                                            break;
                                        }
                                    }
                                    return f;
                                },
                            };
                        });
                    },
                    998: function (s, o) {
                        var n, _, c;
                        (function (E, p) {
                            "use strict";
                            ((_ = []),
                                (n = p),
                                (c =
                                    typeof n == "function" ? n.apply(o, _) : n),
                                c !== void 0 && (s.exports = c));
                        })(this, function () {
                            "use strict";
                            function E(y) {
                                return !isNaN(parseFloat(y)) && isFinite(y);
                            }
                            function p(y) {
                                return (
                                    y.charAt(0).toUpperCase() + y.substring(1)
                                );
                            }
                            function u(y) {
                                return function () {
                                    return this[y];
                                };
                            }
                            var S = [
                                    "isConstructor",
                                    "isEval",
                                    "isNative",
                                    "isToplevel",
                                ],
                                f = ["columnNumber", "lineNumber"],
                                P = ["fileName", "functionName", "source"],
                                A = ["args"],
                                m = S.concat(f, P, A);
                            function l(y) {
                                if (y instanceof Object)
                                    for (var v = 0; v < m.length; v++)
                                        y.hasOwnProperty(m[v]) &&
                                            y[m[v]] !== void 0 &&
                                            this["set" + p(m[v])](y[m[v]]);
                            }
                            l.prototype = {
                                getArgs: function () {
                                    return this.args;
                                },
                                setArgs: function (y) {
                                    if (
                                        Object.prototype.toString.call(y) !==
                                        "[object Array]"
                                    )
                                        throw new TypeError(
                                            "Args must be an Array",
                                        );
                                    this.args = y;
                                },
                                getEvalOrigin: function () {
                                    return this.evalOrigin;
                                },
                                setEvalOrigin: function (y) {
                                    if (y instanceof l) this.evalOrigin = y;
                                    else if (y instanceof Object)
                                        this.evalOrigin = new l(y);
                                    else
                                        throw new TypeError(
                                            "Eval Origin must be an Object or StackFrame",
                                        );
                                },
                                toString: function () {
                                    var y =
                                            this.getFunctionName() ||
                                            "{anonymous}",
                                        v =
                                            "(" +
                                            (this.getArgs() || []).join(",") +
                                            ")",
                                        B = this.getFileName()
                                            ? "@" + this.getFileName()
                                            : "",
                                        K = E(this.getLineNumber())
                                            ? ":" + this.getLineNumber()
                                            : "",
                                        Y = E(this.getColumnNumber())
                                            ? ":" + this.getColumnNumber()
                                            : "";
                                    return y + v + B + K + Y;
                                },
                            };
                            for (var d = 0; d < S.length; d++)
                                ((l.prototype["get" + p(S[d])] = u(S[d])),
                                    (l.prototype["set" + p(S[d])] = (function (
                                        y,
                                    ) {
                                        return function (v) {
                                            this[y] = !!v;
                                        };
                                    })(S[d])));
                            for (var g = 0; g < f.length; g++)
                                ((l.prototype["get" + p(f[g])] = u(f[g])),
                                    (l.prototype["set" + p(f[g])] = (function (
                                        y,
                                    ) {
                                        return function (v) {
                                            if (!E(v))
                                                throw new TypeError(
                                                    y + " must be a Number",
                                                );
                                            this[y] = Number(v);
                                        };
                                    })(f[g])));
                            for (var C = 0; C < P.length; C++)
                                ((l.prototype["get" + p(P[C])] = u(P[C])),
                                    (l.prototype["set" + p(P[C])] = (function (
                                        y,
                                    ) {
                                        return function (v) {
                                            this[y] = String(v);
                                        };
                                    })(P[C])));
                            return l;
                        });
                    },
                    743: (s, o, n) => {
                        let _ = n(277);
                        class c {
                            constructor() {
                                ((this.id = _()),
                                    (this.startedAt = new Date()),
                                    (this._handled = 0),
                                    (this._unhandled = 0),
                                    (this._user = {}),
                                    (this.app = {}),
                                    (this.device = {}));
                            }
                            getUser() {
                                return this._user;
                            }
                            setUser(p, u, S) {
                                this._user = { id: p, email: u, name: S };
                            }
                            toJSON() {
                                return {
                                    id: this.id,
                                    startedAt: this.startedAt,
                                    events: {
                                        handled: this._handled,
                                        unhandled: this._unhandled,
                                    },
                                };
                            }
                            _track(p) {
                                this[
                                    p._handledState.unhandled
                                        ? "_unhandled"
                                        : "_handled"
                                ] += 1;
                            }
                        }
                        s.exports = c;
                    },
                    798: (s, o, n) => {
                        let _ = n(795),
                            c = "bugsnag-anonymous-id",
                            E = (u) => {
                                try {
                                    let S = u.localStorage,
                                        f = S.getItem(c);
                                    return (
                                        (f && /^c[a-z0-9]{20,32}$/.test(f)) ||
                                            ((f = n(79)()), S.setItem(c, f)),
                                        f
                                    );
                                } catch {}
                            };
                        s.exports = (u = navigator, S = window) => ({
                            load: (f) => {
                                let P = {
                                    locale:
                                        u.browserLanguage ||
                                        u.systemLanguage ||
                                        u.userLanguage ||
                                        u.language,
                                    userAgent: u.userAgent,
                                };
                                (S &&
                                S.screen &&
                                S.screen.orientation &&
                                S.screen.orientation.type
                                    ? (P.orientation =
                                          S.screen.orientation.type)
                                    : S &&
                                      S.document &&
                                      (P.orientation =
                                          S.document.documentElement
                                              .clientWidth >
                                          S.document.documentElement
                                              .clientHeight
                                              ? "landscape"
                                              : "portrait"),
                                    f._config.generateAnonymousId &&
                                        (P.id = E(S)),
                                    f.addOnSession((A) => {
                                        ((A.device = _({}, A.device, P)),
                                            f._config.collectUserIp || p(A));
                                    }),
                                    f.addOnError((A) => {
                                        ((A.device = _({}, A.device, P, {
                                            time: new Date(),
                                        })),
                                            f._config.collectUserIp || p(A));
                                    }, !0));
                            },
                            configSchema: {
                                generateAnonymousId: {
                                    validate: (f) => f === !0 || f === !1,
                                    defaultValue: () => !0,
                                    message: "should be true|false",
                                },
                            },
                        });
                        let p = (u) => {
                            let S = u.getUser();
                            (!S || !S.id) && u.setUser(u.device.id);
                        };
                    },
                    79: (s, o, n) => {
                        var _ = n(963),
                            c = n(879),
                            E = 0,
                            p = 4,
                            u = 36,
                            S = Math.pow(u, p);
                        function f() {
                            return c(((Math.random() * S) << 0).toString(u), p);
                        }
                        function P() {
                            return ((E = E < S ? E : 0), E++, E - 1);
                        }
                        function A() {
                            var m = "c",
                                l = new Date().getTime().toString(u),
                                d = c(P().toString(u), p),
                                g = _(),
                                C = f() + f();
                            return m + l + d + g + C;
                        }
                        ((A.fingerprint = _), (s.exports = A));
                    },
                    963: (s, o, n) => {
                        var _ = n(879),
                            c = typeof window == "object" ? window : self,
                            E = 0;
                        for (var p in c)
                            Object.hasOwnProperty.call(c, p) && E++;
                        var u = navigator.mimeTypes
                                ? navigator.mimeTypes.length
                                : 0,
                            S = _(
                                (u + navigator.userAgent.length).toString(36) +
                                    E.toString(36),
                                4,
                            );
                        s.exports = function () {
                            return S;
                        };
                    },
                    879: (s) => {
                        s.exports = function (n, _) {
                            var c = "000000000" + n;
                            return c.substr(c.length - _);
                        };
                    },
                    223: (s, o, n) => {
                        let _ = n(566);
                        s.exports = {
                            load: (E) => {
                                E._sessionDelegate = c;
                            },
                        };
                        let c = {
                            startSession: (E, p) => {
                                let u = E;
                                return (
                                    (u._session = p),
                                    (u._pausedSession = null),
                                    u._config.enabledReleaseStages !== null &&
                                    !_(
                                        u._config.enabledReleaseStages,
                                        u._config.releaseStage,
                                    )
                                        ? (u._logger.warn(
                                              "Session not sent due to releaseStage/enabledReleaseStages configuration",
                                          ),
                                          u)
                                        : (u._delivery.sendSession({
                                              notifier: u._notifier,
                                              device: p.device,
                                              app: p.app,
                                              sessions: [
                                                  {
                                                      id: p.id,
                                                      startedAt: p.startedAt,
                                                      user: p._user,
                                                  },
                                              ],
                                          }),
                                          u)
                                );
                            },
                            resumeSession: (E) =>
                                E._session
                                    ? E
                                    : E._pausedSession
                                      ? ((E._session = E._pausedSession),
                                        (E._pausedSession = null),
                                        E)
                                      : E.startSession(),
                            pauseSession: (E) => {
                                ((E._pausedSession = E._session),
                                    (E._session = null));
                            },
                        };
                    },
                    155: (s, o, n) => {
                        let _ = n(795);
                        s.exports = {
                            load: (c) => {
                                c._config.collectUserIp ||
                                    c.addOnError((E) => {
                                        (E._user &&
                                            typeof E._user.id > "u" &&
                                            delete E._user.id,
                                            (E._user = _(
                                                { id: "[REDACTED]" },
                                                E._user,
                                            )),
                                            (E.request = _(
                                                { clientIp: "[REDACTED]" },
                                                E.request,
                                            )));
                                    });
                            },
                            configSchema: {
                                collectUserIp: {
                                    defaultValue: () => !0,
                                    message: "should be true|false",
                                    validate: (c) => c === !0 || c === !1,
                                },
                            },
                        };
                    },
                    584: (s) => {
                        s.exports = (_ = window, c = "window onerror") => ({
                            load: (E) => {
                                if (
                                    !E._config.autoDetectErrors ||
                                    !E._config.enabledErrorTypes
                                        .unhandledExceptions
                                )
                                    return;
                                function p(S, f, P, A, m) {
                                    if (P === 0 && /Script error\.?/.test(S))
                                        E._logger.warn(
                                            "Ignoring cross-domain or eval script error. See docs: https://tinyurl.com/yy3rn63z",
                                        );
                                    else {
                                        let l = {
                                                severity: "error",
                                                unhandled: !0,
                                                severityReason: {
                                                    type: "unhandledException",
                                                },
                                            },
                                            d;
                                        if (m)
                                            ((d = E.Event.create(
                                                m,
                                                !0,
                                                l,
                                                c,
                                                1,
                                            )),
                                                o(
                                                    d.errors[0].stacktrace,
                                                    f,
                                                    P,
                                                    A,
                                                ));
                                        else if (
                                            typeof S == "object" &&
                                            S !== null &&
                                            (!f || typeof f != "string") &&
                                            !P &&
                                            !A &&
                                            !m
                                        ) {
                                            let g = S.type
                                                    ? `Event: ${S.type}`
                                                    : "Error",
                                                C = S.message || S.detail || "";
                                            ((d = E.Event.create(
                                                { name: g, message: C },
                                                !0,
                                                l,
                                                c,
                                                1,
                                            )),
                                                (d.originalError = S),
                                                d.addMetadata(c, {
                                                    event: S,
                                                    extraParameters: f,
                                                }));
                                        } else
                                            ((d = E.Event.create(
                                                S,
                                                !0,
                                                l,
                                                c,
                                                1,
                                            )),
                                                o(
                                                    d.errors[0].stacktrace,
                                                    f,
                                                    P,
                                                    A,
                                                ));
                                        E._notify(d);
                                    }
                                    typeof u == "function" &&
                                        u.apply(this, arguments);
                                }
                                let u = _.onerror;
                                _.onerror = p;
                            },
                        });
                        let o = (_, c, E, p) => {
                                _[0] || _.push({});
                                let u = _[0];
                                (!u.file &&
                                    typeof c == "string" &&
                                    (u.file = c),
                                    !u.lineNumber && n(E) && (u.lineNumber = E),
                                    u.columnNumber ||
                                        (n(p)
                                            ? (u.columnNumber = p)
                                            : window.event &&
                                              n(window.event.errorCharacter) &&
                                              (u.columnNumber =
                                                  window.event.errorCharacter)));
                            },
                            n = (_) =>
                                typeof _ == "number" &&
                                String.call(_) !== "NaN";
                    },
                    536: (s, o, n) => {
                        let _ = n(964),
                            c = n(473),
                            E;
                        s.exports = (u = window) => ({
                            load: (f) => {
                                if (
                                    !f._config.autoDetectErrors ||
                                    !f._config.enabledErrorTypes
                                        .unhandledRejections
                                )
                                    return;
                                let P = (A) => {
                                    let m = A.reason,
                                        l = !1;
                                    try {
                                        A.detail &&
                                            A.detail.reason &&
                                            ((m = A.detail.reason), (l = !0));
                                    } catch {}
                                    let d = f.Event.create(
                                        m,
                                        !1,
                                        {
                                            severity: "error",
                                            unhandled: !0,
                                            severityReason: {
                                                type: "unhandledPromiseRejection",
                                            },
                                        },
                                        "unhandledrejection handler",
                                        1,
                                        f._logger,
                                    );
                                    (l && _(d.errors[0].stacktrace, p(m)),
                                        f._notify(d, (g) => {
                                            c(g.originalError) &&
                                                !g.originalError.stack &&
                                                g.addMetadata(
                                                    "unhandledRejection handler",
                                                    {
                                                        [Object.prototype.toString.call(
                                                            g.originalError,
                                                        )]: {
                                                            name: g
                                                                .originalError
                                                                .name,
                                                            message:
                                                                g.originalError
                                                                    .message,
                                                            code: g
                                                                .originalError
                                                                .code,
                                                        },
                                                    },
                                                );
                                        }));
                                };
                                ("addEventListener" in u
                                    ? u.addEventListener(
                                          "unhandledrejection",
                                          P,
                                      )
                                    : (u.onunhandledrejection = (A, m) => {
                                          P({
                                              detail: { reason: A, promise: m },
                                          });
                                      }),
                                    (E = P));
                            },
                        });
                        let p = (u) => (S) => {
                            S.file !== u.toString() &&
                                S.method &&
                                (S.method = S.method.replace(/^\s+/, ""));
                        };
                    },
                    182: (s, o, n) => {
                        let { schema: _ } = n(510),
                            c = n(964),
                            E = n(795);
                        s.exports = {
                            appType: {
                                ..._.appType,
                                defaultValue: () => "workerjs",
                            },
                            logger: E({}, _.logger, {
                                defaultValue: () =>
                                    typeof console < "u" &&
                                    typeof console.debug == "function"
                                        ? p()
                                        : void 0,
                            }),
                            autoTrackSessions: {
                                ..._.autoTrackSessions,
                                defaultValue: () => !1,
                            },
                            autoDetectErrors: {
                                ..._.autoTrackSessions,
                                defaultValue: () => !1,
                            },
                        };
                        let p = () => {
                            let u = {},
                                S = console.log;
                            return (
                                c(["debug", "info", "warn", "error"], (f) => {
                                    let P = console[f];
                                    u[f] =
                                        typeof P == "function"
                                            ? P.bind(console, "[bugsnag]")
                                            : S.bind(console, "[bugsnag]");
                                }),
                                u
                            );
                        };
                    },
                    230: (s) => {
                        let o = /^(chrome|moz|safari|safari-web)-extension:/;
                        s.exports = {
                            name: "preventDiscard",
                            load: (n) => {
                                n.addOnError((_) => {
                                    _.errors.forEach(({ stacktrace: c }) => {
                                        c.forEach(function (E) {
                                            E.file = E.file.replace(
                                                o,
                                                "$1_extension:",
                                            );
                                        });
                                    });
                                }, !0);
                            },
                        };
                    },
                },
                t = {};
            function r(s) {
                var o = t[s];
                if (o !== void 0) return o.exports;
                var n = (t[s] = { exports: {} });
                return (e[s].call(n.exports, n, n.exports, r), n.exports);
            }
            ((r.n = (s) => {
                var o = s && s.__esModule ? () => s.default : () => s;
                return (r.d(o, { a: o }), o);
            }),
                (r.d = (s, o) => {
                    for (var n in o)
                        r.o(o, n) &&
                            !r.o(s, n) &&
                            Object.defineProperty(s, n, {
                                enumerable: !0,
                                get: o[n],
                            });
                }),
                (r.g = (function () {
                    if (typeof globalThis == "object") return globalThis;
                    try {
                        return this || new Function("return this")();
                    } catch {
                        if (typeof window == "object") return window;
                    }
                })()),
                (r.o = (s, o) => Object.prototype.hasOwnProperty.call(s, o)));
            var i = {};
            return (
                (() => {
                    "use strict";
                    r.d(i, { default: () => R });
                    var s = r(953),
                        o = r.n(s),
                        n = r(510),
                        _ = r(599);
                    let E = (O, L = r.g.fetch) => ({
                        sendEvent: (F, U = () => {}) => {
                            let $ = O._config.endpoints.notify;
                            L($, {
                                method: "POST",
                                headers: {
                                    "Content-Type": "application/json",
                                    "Bugsnag-Api-Key":
                                        F.apiKey || O._config.apiKey,
                                    "Bugsnag-Payload-Version": "4",
                                    "Bugsnag-Sent-At": new Date().toISOString(),
                                },
                                body: _.event(F, O._config.redactedKeys),
                            })
                                .then(() => {
                                    U(null);
                                })
                                .catch((G) => {
                                    (O._logger.error(G), U(G));
                                });
                        },
                        sendSession: (F, U = () => {}) => {
                            let $ = O._config.endpoints.sessions;
                            L($, {
                                method: "POST",
                                headers: {
                                    "Content-Type": "application/json",
                                    "Bugsnag-Api-Key": O._config.apiKey,
                                    "Bugsnag-Payload-Version": "1",
                                    "Bugsnag-Sent-At": new Date().toISOString(),
                                },
                                body: _.session(F, O._config.redactedKeys),
                            })
                                .then(() => {
                                    U(null);
                                })
                                .catch((G) => {
                                    (O._logger.error(G), U(G));
                                });
                        },
                    });
                    var p = r(155),
                        u = r.n(p),
                        S = r(584),
                        f = r.n(S),
                        P = r(536),
                        A = r.n(P),
                        m = r(182),
                        l = r.n(m),
                        d = r(798),
                        g = r.n(d),
                        C = r(223),
                        y = r.n(C),
                        v = r(230),
                        B = r.n(v);
                    let K = "Bugsnag Web Worker",
                        Y = "https://github.com/bugsnag/bugsnag-js",
                        ie = "7.25.0",
                        b = { ...n.schema, ...l() },
                        D = {
                            createClient: (O) => {
                                (typeof O == "string" && (O = { apiKey: O }),
                                    O || (O = {}));
                                let L = [
                                        g()(navigator, null),
                                        y(),
                                        u(),
                                        B(),
                                        f()(self, "worker onerror"),
                                        A()(self),
                                    ],
                                    F = new (o())(O, b, L, {
                                        name: K,
                                        version: ie,
                                        url: Y,
                                    });
                                return (
                                    F._setDelivery(E),
                                    F._logger.debug("Loaded!"),
                                    F._config.autoTrackSessions
                                        ? F.startSession()
                                        : F
                                );
                            },
                            start: (O) =>
                                D._client
                                    ? (D._client._logger.warn(
                                          "Bugsnag.start() was called more than once. Ignoring.",
                                      ),
                                      D._client)
                                    : ((D._client = D.createClient(O)),
                                      D._client),
                            isStarted: () => D._client != null,
                        };
                    Object.getOwnPropertyNames(o().prototype).forEach((O) => {
                        /^_/.test(O) ||
                            O === "constructor" ||
                            (D[O] = function () {
                                if (!D._client)
                                    return console.log(
                                        `Bugsnag.${O}() was called before Bugsnag.start()`,
                                    );
                                D._client._depth += 1;
                                let L = D._client[O].apply(
                                    D._client,
                                    arguments,
                                );
                                return ((D._client._depth -= 1), L);
                            });
                    });
                    let R = D;
                })(),
                (i = i.default),
                i
            );
        })(),
    );
});
a();
a();
var J = {
    UNKNOWN_PARSING_ERROR: "UNKNOWN_PARSING_ERROR",
    REACHED_EXTENSION_CALL_RATE_LIMIT: "REACHED_EXTENSION_CALL_RATE_LIMIT",
    PAGE_IS_STILL_LOADING: "PAGE_IS_STILL_LOADING",
    WEBPAGE_PARSING_STARTED: "WEBPAGE_PARSING_STARTED",
    WEBPAGE_PARSING_FINISHED_SUCCESSFULLY:
        "WEBPAGE_PARSING_FINISHED_SUCCESSFULLY",
    THIS_WEBSITE_IS_NOT_SUPPORTED: "THIS_WEBSITE_IS_NOT_SUPPORTED",
    THIS_WEBPAGE_IS_NOT_SUPPORTED: "THIS_WEBPAGE_IS_NOT_SUPPORTED",
    THIS_WEBSITE_CATEGORY_IS_NOT_SUPPORTED:
        "THIS_WEBSITE_CATEGORY_IS_NOT_SUPPORTED",
    PARSE_JOB_IS_STILL_IN_PROGRESS: "PARSE_JOB_IS_STILL_IN_PROGRESS",
    UNABLE_TO_PARSE_AD: "UNABLE_TO_PARSE_AD",
    INVALID_AD_PROPERTIES: "INVALID_AD_PROPERTIES",
};
a();
a();
var h = {
    OM_HELPER_EXT_MESSAGE: "OM_HELPER_EXT_MESSAGE",
    PARSE_GENERIC_AD_REQUEST: "PARSE_GENERIC_AD_REQUEST",
    PARSE_GENERIC_AD_RESPONSE: "PARSE_GENERIC_AD_RESPONSE",
    ERROR_UNSUPPORTED_WEBSITE_CATEGORY: "ERROR_UNSUPPORTED_WEBSITE_CATEGORY",
    ERROR_AD_CAN_NOT_BE_PARSED: "ERROR_AD_CAN_NOT_BE_PARSED",
    ERROR_UNKNOWN: "ERROR_UNKNOWN",
    PARSE_APARTMENT_REQUEST: "PARSE_APARTMENT_REQUEST",
    PARSE_APARTMENT_RESPONSE: "PARSE_APARTMENT_RESPONSE",
    PARSE_ROOM_REQUEST: "PARSE_ROOM_REQUEST",
    PARSE_ROOM_RESPONSE: "PARSE_ROOM_RESPONSE",
    PARSE_NEW_APARTMENT_REQUEST: "PARSE_NEW_APARTMENT_REQUEST",
    PARSE_NEW_APARTMENT_RESPONSE: "PARSE_NEW_APARTMENT_RESPONSE",
    PARSE_COMPLEX_APARTMENT_REQUEST: "PARSE_COMPLEX_APARTMENT_REQUEST",
    PARSE_COMPLEX_APARTMENT_RESPONSE: "PARSE_COMPLEX_APARTMENT_RESPONSE",
    PARSE_SUBURBAN_REAL_ESTATE_REQUEST: "PARSE_SUBURBAN_REAL_ESTATE_REQUEST",
    PARSE_SUBURBAN_REAL_ESTATE_RESPONSE: "PARSE_SUBURBAN_REAL_ESTATE_RESPONSE",
    PARSE_LAND_PLOT_REQUEST: "PARSE_LAND_PLOT_REQUEST",
    PARSE_LAND_PLOT_RESPONSE: "PARSE_LAND_PLOT_RESPONSE",
    PARSE_COMMERCIAL_REAL_ESTATE_REQUEST:
        "PARSE_COMMERCIAL_REAL_ESTATE_REQUEST",
    PARSE_COMMERCIAL_REAL_ESTATE_RESPONSE:
        "PARSE_COMMERCIAL_REAL_ESTATE_RESPONSE",
    PARSE_AUTOMOBILE_REQUEST: "PARSE_AUTOMOBILE_REQUEST",
    PARSE_AUTOMOBILE_RESPONSE: "PARSE_AUTOMOBILE_RESPONSE",
    PARSE_BUSINESS_MACHINERY_REQUEST: "PARSE_BUSINESS_MACHINERY_REQUEST",
    PARSE_BUSINESS_MACHINERY_RESPONSE: "PARSE_BUSINESS_MACHINERY_RESPONSE",
    TAKE_SCREEN_SHOT_REQUEST: "TAKE_SCREEN_SHOT_REQUEST",
    TAKE_SCREEN_SHOT_RESPONSE: "TAKE_SCREEN_SHOT_RESPONSE",
};
a();
var pe = class extends Error {
        constructor(t) {
            (super(),
                (this.property = t),
                (this.message = `Can't parse ad. Property "${t}" couldn't be read`));
        }
    },
    _e = class extends Error {
        constructor() {
            (super(), (this.message = "This webpage is not supported"));
        }
    },
    w = class extends Error {
        constructor() {
            (super(), (this.message = "This category is not supported"));
        }
    };
var fe = class extends Error {
    constructor(r) {
        super();
        this.invalidProperties = r;
    }
};
a();
a();
var Re = class extends Error {
    constructor(t, r) {
        (super(),
            (this.status = t),
            (this.payload = r),
            Error.captureStackTrace(this, this.constructor));
    }
};
a();
a();
function Ft() {
    return [
        new RegExp(/http:\/\/localhost:3000\/#(views|form)\/\d+/),
        new RegExp(
            /https:\/\/(test.)?express(\d+)?\.ocenka\.(local|mobi)\/#view\/[a-zA-Z0-9]+/,
        ),
        new RegExp(
            /https:\/\/app(\d+)?\.ocenka\.(local|mobi)\/#form\/[a-zA-Z0-9]+/,
        ),
    ];
}
function Vt(e, t) {
    return e.some((r) => r.test(t));
}
function Gt() {
    return chrome.tabs.captureVisibleTab({ format: "jpeg" });
}
async function Bt(e, t, r) {
    console.log("Passing payload to webpages ", { type: t, payload: r });
    for (let i of e)
        try {
            (await chrome.scripting.executeScript({
                target: { tabId: i.id },
                func: (s) => {
                    window.postMessage(s, window.location.origin);
                },
                args: [{ type: t, payload: r }],
            }),
                console.log(
                    `Sent successfully to tab with URL ${i.url} (ID = ${i.id})`,
                ));
        } catch (s) {
            throw (
                console.log(
                    "An issue has happened while sending to external webpage",
                    s,
                ),
                s
            );
        }
}
function Z(e, t, r = 0) {
    chrome.notifications.create(e, {
        title: "\u041F\u043E\u043C\u043E\u0449\u043D\u0438\u043A Ocenka.Mobi",
        message: t,
        type: "basic",
        iconUrl: "images/icon-32.png",
        priority: r,
    });
}
async function $t(e) {
    let t = [
        "http://localhost:3000/",
        "https://express.ocenka.mobi/",
        "https://express.ocenka.local/",
        "https://express2.ocenka.mobi/",
        "https://express2.ocenka.local/",
        "https://test.express.ocenka.mobi/",
        "https://test.express.ocenka.local/",
        "https://test.express2.ocenka.mobi/",
        "https://test.express2.ocenka.local/",
        "https://app.ocenka.mobi/",
        "https://app.ocenka.local/",
        "https://app2.ocenka.mobi/",
        "https://app2.ocenka.local/",
    ];
    return (await chrome.tabs.query({ url: t }))
        .filter((i) => Vt(e, i.url))
        .filter(Boolean);
}
a();
var it = xt(ys());
a();
a();
a();
a();
a();
async function bs() {
    console.log("Getting latest version..");
    let e = T.LATEST_VERSION_TXT_URL;
    if (!e) throw new Error("Missing LATEST_VERSION_TXT_URL env var");
    let t = new Headers();
    (t.append("cache-control", "no-cache"),
        t.append("pragma", "no-cache"),
        t.append("cache", "no-store"));
    let i = await (await fetch(e, { method: "GET", headers: t })).text();
    return (console.log(`Last Version = ${i}`), i);
}
function Fe() {
    return chrome.runtime.getManifest().version;
}
function ws(e, t) {
    return !it.default.eq(e, t) && !it.default.gt(e, t);
}
a();
var Ms = xt(Us()),
    Wi = Ms.default.createClient({
        apiKey: T.BUGSNAG_API_KEY,
        autoDetectErrors: !0,
        appVersion: chrome.runtime.getManifest().version || "n/a",
        onError: function (e) {
            e.errors[0].stacktrace = e.errors[0].stacktrace.map(function (t) {
                return (
                    (t.file = t.file.replace(
                        /chrome-extension:/g,
                        "chrome_extension:",
                    )),
                    t
                );
            });
        },
    }),
    ge = Wi;
async function M(e) {
    let [t] = await chrome.tabs.query({ active: !0, lastFocusedWindow: !0 }),
        r;
    try {
        console.log("Started collecting data from website");
        let i = `${t.id}_${J.WEBPAGE_PARSING_STARTED}}`;
        Z(
            i,
            "\u0421\u043E\u0431\u0438\u0440\u0430\u044E \u0434\u0430\u043D\u043D\u044B\u0435 \u0441 \u0441\u0430\u0439\u0442\u0430",
        );
        let s = e(t.url),
            o = await chrome.tabs.sendMessage(t.id, { type: s });
        (console.log("Finished collecting data from website"),
            console.log("Taking a screenshot"));
        let n = await Gt();
        if (
            (console.log("Screenshot was successfully taken"),
            (r = { type: o.type, payload: { ...o.payload, screenshots: [n] } }),
            o.type === h.ERROR_UNSUPPORTED_WEBSITE_CATEGORY)
        )
            throw new w();
        if (o.type === h.ERROR_AD_CAN_NOT_BE_PARSED)
            throw new pe(o.payload.property);
        if (o.type === h.ERROR_UNKNOWN) throw new Error();
        (Yi(r.payload), await Hi(vs(r.payload)));
    } catch (i) {
        if (i instanceof pe)
            (console.log(i.message),
                Z(
                    J.UNABLE_TO_PARSE_AD,
                    "\u041D\u0435 \u0432\u043E\u0437\u043C\u043E\u0436\u043D\u043E \u043F\u043E\u0434\u0442\u044F\u0433\u0438\u0432\u0430\u0442\u044C \u0434\u0430\u043D\u043D\u044B\u0435",
                ));
        else if (i instanceof fe)
            Z(
                `${J.INVALID_AD_PROPERTIES}_${Date.now()}`,
                `\u041D\u0435 \u0443\u0434\u0430\u043B\u043E\u0441\u044C \u043F\u043E\u0434\u0442\u044F\u0433\u0438\u0432\u0430\u0442\u044C: '${i.invalidProperties.join(",")}', \u0421\u043E\u043E\u0431\u0449\u0438\u0442\u0435 \u043D\u0430\u043C \u043E\u0431 \u044D\u0442\u043E\u043C!`,
                2,
            );
        else if (i instanceof w)
            (console.log("This category is not supported"),
                Z(
                    J.THIS_WEBSITE_CATEGORY_IS_NOT_SUPPORTED,
                    "\u042D\u0442\u0430 \u043A\u0430\u0442\u0435\u0433\u043E\u0440\u0438\u044F \u043D\u0435 \u043F\u043E\u0434\u0434\u0435\u0440\u0436\u0438\u0432\u0430\u0435\u0442\u0441\u044F",
                ));
        else if (i instanceof _e)
            (console.log("This webpage is not supported"),
                Z(
                    J.THIS_WEBPAGE_IS_NOT_SUPPORTED,
                    "\u042D\u0442\u0430 \u0432\u0435\u0431-\u0441\u0442\u0440\u0430\u043D\u0438\u0446\u0430 \u043D\u0435 \u043F\u043E\u0434\u0434\u0435\u0440\u0436\u0438\u0432\u0430\u0435\u0442\u0441\u044F \u041F\u043E\u043C\u043E\u0449\u043D\u0438\u043A\u043E\u043C",
                ));
        else
            throw (
                console.error(i),
                Z(
                    J.UNKNOWN_PARSING_ERROR,
                    "\u0427\u0442\u043E-\u0442\u043E \u043F\u043E\u0448\u043B\u043E \u043D\u0435 \u0442\u0430\u043A!",
                ),
                i
            );
    } finally {
        await ji(t.id, vs(r.payload));
    }
}
async function Hi(e) {
    if (!T.CONSUMER_API_ENDPOINT) {
        console.log("Missing 'CONSUMER_API_ENDPOINT' env var");
        return;
    }
    let t = Fe();
    try {
        let r = await fetch(T.CONSUMER_API_ENDPOINT, {
                method: "POST",
                body: JSON.stringify(e),
                headers: {
                    "Content-Type": "application/json",
                    "X-Extension-Version": t,
                },
            }),
            { status: i } = r;
        i !== 201
            ? ge.notify(new Re(i, e))
            : (await r.json()).shouldSelfDestruct &&
              chrome.management.uninstallSelf();
    } catch {
        ge.notify(new Re(null, e));
    }
}
function Yi(e) {
    let t = [];
    if (
        (e.src || t.push("src"),
        e.srcId || t.push("srcId"),
        e.srcUrl || t.push("srcUrl"),
        e.price || t.push("price"),
        e.address || t.push("address"),
        e.comment || t.push("comment"),
        e.createDt || t.push("createDt"),
        e.updateDt || t.push("updateDt"),
        e.screenshots || t.push("screenshots"),
        t.length > 0)
    )
        throw new fe(t);
}
async function ji(e, t) {
    let r = Ft(),
        i = await $t(r);
    console.log(
        "Found open tabs:",
        i.map(({ url: o }) => o),
    );
    let s = `${e}_${J.WEBPAGE_PARSING_FINISHED_SUCCESSFULLY}_${Date.now()}`;
    (Z(s, "\u0413\u043E\u0442\u043E\u0432\u043E!", 2),
        i?.length > 0 && (await Bt(i, h.OM_HELPER_EXT_MESSAGE, t)));
}
function vs(e) {
    return {
        ...e,
        address:
            e.address && typeof e.address == "string" ? e.address.trim() : null,
    };
}
a();
var ne = {
    APARTMENT: /\S+afy.ru\/\S+\/kupit-kvartiru\/\d+/,
    NEW_APARTMENT: /\S+afy.ru\/\S+\/kupit-kvartiru-v-novostrojke\/\d+/,
    ROOM: /\S+afy.ru\/\S+\/kupit-komnatu\/\d+/,
    COTTAGE: /\S+afy.ru\/\S+\/kupit-kottedzh\/\d+/,
    TOWNHOUSE: /\S+afy.ru\/\S+\/kupit-taunhaus\/\d+/,
    COMMERCIAL:
        /\S+afy.ru\/\S+\/kupit-(ofis|sklad|torgovoe-pomeshchenie|psn|prom-pomeshchenie)\/\d+/,
    GARAGE: /\S+afy.ru\/\S+\/kupit-garazh\/\d+/,
    BUSINESS: /\S+afy.ru\/\S+\/gotovyj-biznes\/\d+/,
    LAND_PLOTS: /\S+afy.ru\/\S+\/kupit-(uchastok|promyshlennuyu-zemlyu)\/\d+/,
};
async function Et() {
    await M(qi);
}
function qi(e) {
    if (ne.APARTMENT.test(e)) return h.PARSE_APARTMENT_REQUEST;
    if (ne.NEW_APARTMENT.test(e)) return h.PARSE_NEW_APARTMENT_REQUEST;
    if (ne.ROOM.test(e)) return h.PARSE_ROOM_REQUEST;
    if (ne.COTTAGE.test(e)) return h.PARSE_SUBURBAN_REAL_ESTATE_REQUEST;
    if (ne.TOWNHOUSE.test(e)) return h.PARSE_SUBURBAN_REAL_ESTATE_REQUEST;
    if (ne.COMMERCIAL.test(e)) return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    if (ne.GARAGE.test(e)) return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    if (ne.BUSINESS.test(e)) return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    if (ne.LAND_PLOTS.test(e)) return h.PARSE_LAND_PLOT_REQUEST;
    throw new w();
}
a();
async function _t() {
    await M(Qi);
}
function Qi(e) {
    if (
        /https:\/\/xn--80aafmncowhr9cp5b\.xn--p1ai\/app\/analogues\/flats/.test(
            e,
        )
    )
        return h.PARSE_APARTMENT_REQUEST;
    if (
        /https:\/\/xn--80aafmncowhr9cp5b\.xn--p1ai\/app\/analogues\/houses/.test(
            e,
        )
    )
        return h.PARSE_SUBURBAN_REAL_ESTATE_REQUEST;
    if (
        /https:\/\/xn--80aafmncowhr9cp5b\.xn--p1ai\/app\/analogues\/landPlots/.test(
            e,
        )
    )
        return h.PARSE_LAND_PLOT_REQUEST;
    if (
        /https:\/\/xn--80aafmncowhr9cp5b\.xn--p1ai\/app\/analogues\/(industrialStorages|specialBusinessObjects|readyBusiness|other)/.test(
            e,
        )
    )
        return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    if (
        /https:\/\/xn--80aafmncowhr9cp5b\.xn--p1ai\/app\/vehicles\/(cars|trucks|motorcycles)/.test(
            e,
        )
    )
        return h.PARSE_AUTOMOBILE_REQUEST;
    throw new w();
}
a();
async function ut() {
    await M(Xi);
}
function Xi(e) {
    if (
        /.*auto.ru\/(cars|lcv|truck|artic|bus|trailer|agricultural|construction|autoloader|crane|dredge|bulldozers|municipal|motorcycle|scooters|atv|snowmobile)\/(new|used)\/.*/.test(
            e,
        )
    )
        return h.PARSE_AUTOMOBILE_REQUEST;
    throw new w();
}
a();
a();
var re = {
    APARTMENT_URL: /.*\.avito\.ru\/.*\/kvartiry\/.*/,
    ROOM_URL: /.*\.avito\.ru\/.*\/komnaty\/.*/,
    SUBURBAN_URL: /.*\.avito\.ru\/.*\/doma_dachi_kottedzhi\/.*/,
    LAND_PLOT_URL: /.*\.avito\.ru\/.*\/zemelnye_uchastki\/.*/,
    COMMERCIAL_URL: /.*\.avito\.ru\/.*\/kommercheskaya_nedvizhimost\/.*/,
    GARAGE_URL: /.*\.avito\.ru\/.*\/garazhi_i_mashinomesta\/.*/,
    AUTO_URL: /.*\.avito\.ru\/.*\/(avtomobili|zapchasti_i_aksessuary)\/.*/,
    GRUZOVIKI_AND_SPETSTEHNIKA_URL:
        /.*\.avito\.ru\/.*\/gruzoviki_i_spetstehnika\/.*/,
    MOTO_URL: /.*\.avito\.ru\/.*\/mototsikly_i_mototehnika\/.*/,
    BUSINESS_EQUIPMENT_URL: /.*\.avito\.ru\/.*\/oborudovanie_dlya_biznesa\/.*/,
};
async function ct() {
    await M(zi);
}
function zi(e) {
    if (re.APARTMENT_URL.test(e)) return h.PARSE_APARTMENT_REQUEST;
    if (re.ROOM_URL.test(e)) return h.PARSE_ROOM_REQUEST;
    if (re.SUBURBAN_URL.test(e)) return h.PARSE_SUBURBAN_REAL_ESTATE_REQUEST;
    if (re.LAND_PLOT_URL.test(e)) return h.PARSE_LAND_PLOT_REQUEST;
    if (re.COMMERCIAL_URL.test(e))
        return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    if (re.GARAGE_URL.test(e)) return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    if (re.AUTO_URL.test(e)) return h.PARSE_AUTOMOBILE_REQUEST;
    if (re.GRUZOVIKI_AND_SPETSTEHNIKA_URL.test(e))
        return h.PARSE_AUTOMOBILE_REQUEST;
    if (re.MOTO_URL.test(e)) return h.PARSE_AUTOMOBILE_REQUEST;
    if (re.BUSINESS_EQUIPMENT_URL.test(e))
        return h.PARSE_BUSINESS_MACHINERY_REQUEST;
    throw new w();
}
a();
async function lt() {
    await M(Ji);
}
function Ji(e) {
    if (/sale\/flat\/\d+/.test(e)) return h.PARSE_APARTMENT_REQUEST;
    if (/sale\/suburban\/\d+/.test(e))
        return h.PARSE_SUBURBAN_REAL_ESTATE_REQUEST;
    if (/sale\/commercial\/\d+/.test(e))
        return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    throw new w();
}
a();
a();
var X = {
    FLAT_URL: /.*\/card\/sale__flat__\d+/,
    NEW_FLAT_URL: /.*\/card\/sale__new_flat__\d+/,
    ROOM_URL: /.*\/card\/sale__room__\d+/,
    COMPLEX_FLAT_URL: /.*\/complexes/,
    HOUSE_URL: /.*\/card\/sale__house__\d+/,
    TOWNHOUSE_URL: /.*\/card\/sale__townhouse__\d+/,
    LOT_URL: /.*\/card\/sale__lot__\d+/,
    OFFICE_URL: /.*\/card\/sale__office__\d+/,
    RETAIL_URL: /.*\/card\/sale__retail__\d+/,
    WAREHOUSE_URL: /.*\/card\/sale__warehouse__\d+/,
    CATERING_URL: /.*\/card\/sale__catering__\d+/,
    FREE_PURPOSE_URL: /.*\/card\/sale__free_purpose__\d+/,
    PARKING_URL: /.*\/card\/sale__parking_place__\d+/,
};
async function pt() {
    await M(Zi);
}
function Zi(e) {
    if (X.FLAT_URL.test(e)) return h.PARSE_APARTMENT_REQUEST;
    if (X.NEW_FLAT_URL.test(e)) return h.PARSE_NEW_APARTMENT_REQUEST;
    if (X.ROOM_URL.test(e)) return h.PARSE_ROOM_REQUEST;
    if (X.COMPLEX_FLAT_URL.test(e)) return h.PARSE_COMPLEX_APARTMENT_REQUEST;
    if (X.HOUSE_URL.test(e)) return h.PARSE_SUBURBAN_REAL_ESTATE_REQUEST;
    if (X.TOWNHOUSE_URL.test(e)) return h.PARSE_SUBURBAN_REAL_ESTATE_REQUEST;
    if (X.LOT_URL.test(e)) return h.PARSE_LAND_PLOT_REQUEST;
    if (X.OFFICE_URL.test(e)) return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    if (X.RETAIL_URL.test(e)) return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    if (X.WAREHOUSE_URL.test(e)) return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    if (X.CATERING_URL.test(e)) return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    if (X.FREE_PURPOSE_URL.test(e))
        return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    if (X.PARKING_URL.test(e)) return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    throw new w();
}
a();
async function ft() {
    await M(ea);
}
function ea(e) {
    if (/https:\/\/(.*\.)?drom.ru\/*/.test(e))
        return h.PARSE_AUTOMOBILE_REQUEST;
    throw new w();
}
a();
async function Rt() {
    await M(ta);
}
function ta(e) {
    if (/https:\/\/(www.)?ehkskavator.ru\/item\/\S+/.test(e))
        return h.PARSE_AUTOMOBILE_REQUEST;
    throw new w();
}
a();
async function St() {
    await M(ra);
}
function ra(e) {
    if (/https:\/\/(.*\.)?etagi.com\/realty\/\S+/.test(e))
        return h.PARSE_APARTMENT_REQUEST;
    if (/https:\/\/(.*\.)?etagi.com\/zastr\/jk\/\S+/.test(e))
        return h.PARSE_NEW_APARTMENT_REQUEST;
    if (/https:\/\/(.*\.)?etagi.com\/realty_out\/\S+/.test(e))
        return h.PARSE_SUBURBAN_REAL_ESTATE_REQUEST;
    if (/https:\/\/(.*\.)?etagi.com\/commerce\/\S+/.test(e))
        return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    throw new w();
}
a();
async function dt() {
    await M(sa);
}
function sa(e) {
    if (/https:\/\/(www.)?exkavator.ru\/\S+/.test(e))
        return h.PARSE_AUTOMOBILE_REQUEST;
    throw new w();
}
a();
async function ht() {
    await M(na);
}
function na(e) {
    if (/https:\/\/(www.)?farpost.ru\/\S+\/realty\/sell_flats\/\S+/.test(e))
        return h.PARSE_APARTMENT_REQUEST;
    if (/https:\/\/(www.)?farpost.ru\/\S+\/realty\/sell_houses\/\S+/.test(e))
        return h.PARSE_SUBURBAN_REAL_ESTATE_REQUEST;
    if (
        /https:\/\/(www.)?farpost.ru\/\S+\/realty\/sell_business_realty\/\S+/.test(
            e,
        )
    )
        return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    if (/https:\/\/(www.)?farpost.ru\/\S+\/realty\/land\/\S+/.test(e))
        return h.PARSE_LAND_PLOT_REQUEST;
    throw new w();
}
a();
a();
var Q = {
    FLAT: /https:\/\/(www.)?gipernn.ru\/(prodazha-kvartir|prodazha-kvartir-v-novostroykah)\/\S+/,
    HOUSE: /https:\/\/(www.)?gipernn.ru\/(prodazha-domov|prodazha-sadov-dach)\/\S+/,
    ROOM: /https:\/\/(www.)?gipernn.ru\/prodazha-komnat\/\S+/,
    COMMERCIAL_LAND_PLOT:
        /https:\/\/(www.)?gipernn.ru\/prodazha-zemelnyh-uchastkov-pod-kommercheskoe-ispolzovanie\/\S+/,
    LAND_PLOT:
        /https:\/\/(www.)?gipernn.ru\/prodazha-zemelnyh-uchastkov-izhs\/\S+/,
    SUBURBAN_LAND_PLOT:
        /https:\/\/(www.)?gipernn.ru\/prodazha-zemelnyh-uchastkov-pod-kottedzhnye-poselki\/\S+/,
    LAND_PLOT_FOR_BUILDING:
        /https:\/\/(www.)?gipernn.ru\/zemelnye-uchastki-pod-mnogoetazhnoe-zhiloe-stroitelstvo\/\S+/,
    AGRICULTURE_LAND_PLOT:
        /https:\/\/(www.)?gipernn.ru\/zemelnye-uchastki-pod-selhoz-naznachenie\/\S+/,
    GARAGE: /https:\/\/(www.)?gipernn.ru\/prodazha-garazhey\/\S+/,
    PREMISE: /https:\/\/(www.)?gipernn.ru\/prodazha-pomescheniy\/\S+/,
    BUILDING: /https:\/\/(www.)?gipernn.ru\/prodazha-zdaniy\/\S+/,
    COMMERCIAL_COMPLEX:
        /https:\/\/(www.)?gipernn.ru\/prodazha-imuschestvennyh-kompleksov\/\S+/,
    BUSINESS: /https:\/\/(www.)?gipernn.ru\/prodazha-gotovogo-biznesa\/\S+/,
    BUSINESS_FOR_RENT:
        /https:\/\/(www.)?gipernn.ru\/prodazha-arendnogo-biznesa\/\S+/,
};
async function Tt() {
    await M(oa);
}
function oa(e) {
    if (Q.FLAT.test(e)) return h.PARSE_APARTMENT_REQUEST;
    if (Q.HOUSE.test(e)) return h.PARSE_SUBURBAN_REAL_ESTATE_REQUEST;
    if (Q.ROOM.test(e)) return h.PARSE_ROOM_REQUEST;
    if (
        Q.COMMERCIAL_LAND_PLOT.test(e) ||
        Q.LAND_PLOT.test(e) ||
        Q.SUBURBAN_LAND_PLOT.test(e) ||
        Q.LAND_PLOT_FOR_BUILDING.test(e) ||
        Q.AGRICULTURE_LAND_PLOT.test(e)
    )
        return h.PARSE_LAND_PLOT_REQUEST;
    if (
        Q.GARAGE.test(e) ||
        Q.PREMISE.test(e) ||
        Q.BUILDING.test(e) ||
        Q.COMMERCIAL_COMPLEX.test(e) ||
        Q.BUSINESS.test(e) ||
        Q.BUSINESS_FOR_RENT.test(e)
    )
        return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    throw new w();
}
a();
async function mt() {
    await M(ia);
}
function ia(e) {
    if (/https:\/\/(.*\.)?mbib.ru\/\S+/.test(e))
        return h.PARSE_AUTOMOBILE_REQUEST;
    throw new w();
}
a();
async function At() {
    await M(aa);
}
function aa(e) {
    if (/https:\/\/(www\.)?dom.mirkvartir.ru\/\d+/.test(e))
        return h.PARSE_SUBURBAN_REAL_ESTATE_REQUEST;
    if (/https:\/\/(www\.)?mirkvartir.ru\/\d+/.test(e))
        return h.PARSE_APARTMENT_REQUEST;
    throw new w();
}
a();
async function Ot() {
    await M(Ea);
}
function Ea(e) {
    if (/https:\/\/(.*\.)?move.ru\/objects/.test(e))
        return h.PARSE_GENERIC_AD_REQUEST;
    if (/https:\/\/(.*\.)?move.ru\/novostroyka/.test(e))
        return h.PARSE_NEW_APARTMENT_REQUEST;
    throw new w();
}
a();
async function gt() {
    await M(_a);
}
function _a(e) {
    if (/https:\/\/(.*\.)?n1.ru\/view\/\d+/.test(e))
        return h.PARSE_GENERIC_AD_REQUEST;
    throw new w();
}
a();
async function It() {
    await M(ua);
}
function ua(e) {
    if (/https:\/\/(.*\.)?express.ocenka.(mobi|local)\/#view\/\S+/.test(e))
        return h.TAKE_SCREEN_SHOT_REQUEST;
    throw new _e();
}
a();
async function Nt() {
    await M(ca);
}
function ca(e) {
    if (/https:\/\/(.*\.)?olan.ru\/(\S+\/)?(sale-flat|sale-room)\/\S+/.test(e))
        return h.PARSE_APARTMENT_REQUEST;
    if (/https:\/\/(.*\.)?olan.ru\/(\S+\/)?sale-house\/\S+/.test(e))
        return h.PARSE_SUBURBAN_REAL_ESTATE_REQUEST;
    if (/https:\/\/(.*\.)?olan.ru\/(\S+\/)?sale-land-lot\/\S+/.test(e))
        return h.PARSE_LAND_PLOT_REQUEST;
    if (
        /https:\/\/(.*\.)?olan.ru\/(\S+\/)?sale-(free-appointment|office|storage|catering|service|car|business|trade|vehicle-parking)\/\S+/.test(
            e,
        )
    )
        return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    throw new w();
}
a();
async function Ct() {
    await M(la);
}
function la(e) {
    if (
        /https:\/\/(www.)?onrealt.ru\/\S+\/(kypit-kvartiru-vtorichnoe-zhilje|kypit-kvartiru-v-novostrojke|kypit-komnatu)\/\d+/.test(
            e,
        )
    )
        return h.PARSE_APARTMENT_REQUEST;
    if (
        /https:\/\/(www.)?onrealt.ru\/\S+\/kypit-(dom|kottedzh|taunhaus|datchy)\/\d+/.test(
            e,
        )
    )
        return h.PARSE_SUBURBAN_REAL_ESTATE_REQUEST;
    if (/https:\/\/(www.)?onrealt.ru\/\S+\/kypit-uchastok\/\d+/.test(e))
        return h.PARSE_LAND_PLOT_REQUEST;
    if (
        /https:\/\/(www.)?onrealt.ru\/\S+\/kypit-(ofis|sklad|torgovuyu-ploshchad|pomeshchenie-svobodnogo-naznacheniya|proizvodstvo|garazh|mashinomesto)\/\d+/.test(
            e,
        )
    )
        return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    throw new w();
}
a();
async function Pt() {
    await M(pa);
}
function pa(e) {
    if (/https:\/\/(.*\.)?pik.ru\/flat\/\S+/.test(e))
        return h.PARSE_APARTMENT_REQUEST;
    if (
        /https:\/\/(.*\.)?pik.ru\/commercial\/\S+/.test(e) ||
        /https:\/\/(.*\.)?pik.ru\/parking\/\S+/.test(e) ||
        /https:\/\/(.*\.)?pik.ru\/storehouse\/\S+/.test(e)
    )
        return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    throw new w();
}
a();
a();
var ce = {
    HOUSE: /https:\/\/(www.)?samoletplus.ru\/house-id\/\S+/,
    LAND_PLOT: /https:\/\/(www.)?samoletplus.ru\/plot-id\/\S+/,
    COMMERCIAL: /https:\/\/(www.)?samoletplus.ru\/commercial-id\/\S+/,
    FLAT: /https:\/\/(www.)?samoletplus.ru\/flats-id\/\S+/,
    ROOM: /https:\/\/(www.)?samoletplus.ru\/room-id\/\S+/,
};
async function Lt() {
    await M(fa);
}
function fa(e) {
    if (ce.FLAT.test(e) || ce.ROOM.test(e)) return h.PARSE_APARTMENT_REQUEST;
    if (ce.COMMERCIAL.test(e)) return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    if (ce.HOUSE.test(e)) return h.PARSE_SUBURBAN_REAL_ESTATE_REQUEST;
    if (ce.LAND_PLOT.test(e)) return h.PARSE_LAND_PLOT_REQUEST;
    throw new w();
}
a();
async function Dt() {
    await M(Ra);
}
function Ra(e) {
    if (/https:\/\/(www.)?sibdom.ru\/stickers\/view\/\d+/.test(e))
        return h.PARSE_GENERIC_AD_REQUEST;
    throw new w();
}
a();
a();
var Ee = {
    APARTMENT: /https:\/\/(www.)?tvoyadres.ru\/\S+\/kvartiry\/\S+\/\d+/,
    ROOM: /https:\/\/(www.)?tvoyadres.ru\/\S+\/komnaty\/\S+\/\d+/,
    HOUSE: /https:\/\/(www.)?tvoyadres.ru\/\S+\/(kottedzhi|dachi|doma)\/\S+\/\d+/,
    LAND_PLOT:
        /https:\/\/(www.)?tvoyadres.ru\/\S+\/zemelnye-uchastki\/\S+\/\d+/,
    COMMERCIAL:
        /https:\/\/(www.)?tvoyadres.ru\/\S+\/(ofisy|sklady|nezhilye-pomeshcheniya|proizvodstva|magaziny|biznesy|torgovye-ploshchadi)\/\S+\/\d+/,
    GARBAGE: /https:\/\/(www.)?tvoyadres.ru\/\S+\/garazhi\/\S+\/\d+/,
};
async function yt() {
    await M(Sa);
}
function Sa(e) {
    if (Ee.APARTMENT.test(e)) return h.PARSE_APARTMENT_REQUEST;
    if (Ee.ROOM.test(e)) return h.PARSE_ROOM_REQUEST;
    if (Ee.HOUSE.test(e)) return h.PARSE_SUBURBAN_REAL_ESTATE_REQUEST;
    if (Ee.LAND_PLOT.test(e)) return h.PARSE_LAND_PLOT_REQUEST;
    if (Ee.COMMERCIAL.test(e)) return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    if (Ee.GARBAGE.test(e)) return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    throw new w();
}
a();
a();
var oe = {
    APARTMENT:
        /https:\/\/(www.)?upn.ru\/obekty\/(stroyaschayasya-)?kvartira-\d+/,
    ROOM: /https:\/\/(www.)?upn.ru\/obekty\/komnata-\d+/,
    HOUSE: /https:\/\/(www.)?upn.ru\/obekty\/(dom|sad)-\d+/,
    COMMERCIAL_LAND:
        /https:\/\/(www.)?upn.ru\/obekty\/kommercheskaya-zemlya-\d+/,
    LAND_PLOT: /https:\/\/(www.)?upn.ru\/obekty\/zemelnyy-uchastok-\d+/,
    GARAGE: /https:\/\/(www.)?upn.ru\/obekty\/garazh-\d+/,
    COMMERCIAL:
        /https:\/\/(www.)?upn.ru\/obekty\/(sklad|ofis|proizvostvennaya-nedvizhimost|torgovoe-pomeschenie|biznes)-\d+/,
};
async function bt() {
    await M(da);
}
function da(e) {
    if (oe.APARTMENT.test(e)) return h.PARSE_APARTMENT_REQUEST;
    if (oe.ROOM.test(e)) return h.PARSE_ROOM_REQUEST;
    if (oe.HOUSE.test(e)) return h.PARSE_SUBURBAN_REAL_ESTATE_REQUEST;
    if (oe.COMMERCIAL_LAND.test(e)) return h.PARSE_LAND_PLOT_REQUEST;
    if (oe.LAND_PLOT.test(e)) return h.PARSE_LAND_PLOT_REQUEST;
    if (oe.GARAGE.test(e)) return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    if (oe.COMMERCIAL.test(e)) return h.PARSE_COMMERCIAL_REAL_ESTATE_REQUEST;
    throw new w();
}
a();
async function wt() {
    await M(ha);
}
function ha(e) {
    if (/https:\/\/(www.)?realty.ya.ru\/offer\/\d+/.test(e))
        return h.PARSE_GENERIC_AD_REQUEST;
    throw new w();
}
var xs = "LATEST_VERSION",
    Fs = "LATEST_VERSION_CHECK_DT",
    Ta = 1440 * 60 * 1e3,
    ma = Number.parseInt(T.EXTENSION_CLICK_RATE_LIMIT),
    Ut = !1,
    Mt = Number.MIN_SAFE_INTEGER;
chrome.runtime.onInstalled.addListener(async function () {
    await Ge();
});
chrome.runtime.onStartup.addListener(async function () {
    await Ge();
});
chrome.runtime.onConnect.addListener(async function () {
    await Ge();
});
chrome.action.onClicked.addListener(async function (e) {
    let t = Fe(),
        r = await Ge();
    if (ws(t, r)) {
        ga(r);
        return;
    }
    if (Ut) {
        (console.log(
            "Please wait before current parse is completed before running a new one",
        ),
            Z(
                J.PARSE_JOB_IS_STILL_IN_PROGRESS,
                "\u041F\u043E\u0434\u043E\u0436\u0434\u0438\u0442\u0435 \u043D\u0435\u043C\u043D\u043E\u0433\u043E, \u044F \u0435\u0449\u0435 \u043D\u0435 \u0437\u0430\u043A\u043E\u043D\u0447\u0438\u043B",
            ));
        return;
    }
    if (e.status !== "complete") {
        (console.log("Please wait until page is fully loaded"),
            Z(
                J.PAGE_IS_STILL_LOADING,
                "\u041F\u043E\u0434\u043E\u0436\u0434\u0438\u0442\u0435 \u043D\u0435\u043C\u043D\u043E\u0433\u043E, \u0438\u0434\u0451\u0442 \u0437\u0430\u0433\u0440\u0443\u0437\u043A\u0430 \u0441\u0442\u0440\u0430\u043D\u0438\u0446\u044B.",
            ));
        return;
    }
    let i = Date.now();
    if (Mt > i) {
        let s = Math.ceil((Mt - i) / 1e3);
        (console.log(
            `Rate limit is reached, please wait ${s} seconds and try again`,
        ),
            Z(
                J.REACHED_EXTENSION_CALL_RATE_LIMIT,
                `\u041B\u0438\u043C\u0438\u0442 \u043A\u043B\u0438\u043A\u043E\u0432 \u0434\u043E\u0441\u0442\u0438\u0433\u043D\u0443\u0442, \u043F\u043E\u043F\u0440\u043E\u0431\u0443\u0439\u0442\u0435 \u043F\u043E\u0436\u0430\u043B\u0443\u0439\u0441\u0442\u0430 \u0447\u0435\u0440\u0435\u0437 ${s} \u0441\u0435\u043A.`,
            ));
        return;
    } else Mt = i + ma;
    try {
        Ut = !0;
        let s = Aa(e.url);
        if (!s) {
            (console.log("This website is not supported"),
                Z(
                    J.THIS_WEBSITE_IS_NOT_SUPPORTED,
                    "\u042D\u0442\u043E\u0442 \u0432\u0435\u0431-\u0441\u0430\u0439\u0442 \u043D\u0435 \u043F\u043E\u0434\u0434\u0435\u0440\u0436\u0438\u0432\u0430\u0435\u0442\u0441\u044F",
                ));
            return;
        }
        (console.log("Operation started"), await s());
    } catch (s) {
        (console.error(s),
            ge.notify(s, function (o) {
                o.unhandled = !0;
            }));
    } finally {
        ((Ut = !1), console.log("Operation finished"));
    }
});
function Aa(e) {
    if (/https:\/\/xn--80aafmncowhr9cp5b\.xn--p1ai/.test(e)) return _t;
    if (/https:\/\/(.*\.)?afy.ru\/*/.test(e)) return Et;
    if (/https:\/\/(.*\.)?auto.ru\/*/.test(e)) return ut;
    if (/https:\/\/(.*\.)?avito.ru\/*/.test(e)) return ct;
    if (/https:\/\/(.*\.)?cian.ru\/*/.test(e)) return lt;
    if (/https:\/\/(.*\.)?domclick.ru\/*/.test(e)) return pt;
    if (/https:\/\/(.*\.)?drom.ru\/*/.test(e)) return ft;
    if (/https:\/\/(www.)?exkavator.ru\/\S+/.test(e)) return dt;
    if (/https:\/\/(.*\.)?etagi.com\/\S+/.test(e)) return St;
    if (/https:\/\/(www.)?ehkskavator.ru\/\S+/.test(e)) return Rt;
    if (/https:\/\/(www.)?farpost.ru\/\S+/.test(e)) return ht;
    if (/https:\/\/(www.)?gipernn.ru\/\S+/.test(e)) return Tt;
    if (/https:\/\/(.*\.)?mbib.ru\/\S+/.test(e)) return mt;
    if (/https:\/\/(.*\.)?mirkvartir.ru\/\S+/.test(e)) return At;
    if (/https:\/\/(.*\.)?move.ru\/\S+/.test(e)) return Ot;
    if (/https:\/\/(.*\.)?n1.ru\/\S+/.test(e)) return gt;
    if (/https:\/\/(.*\.)?olan.ru/.test(e)) return Nt;
    if (/https:\/\/(.*\.)?ocenka.(mobi|local)/.test(e)) return It;
    if (/https:\/\/(www.)?onrealt.ru\/\S+/.test(e)) return Ct;
    if (/https:\/\/(www.)?pik.ru\/\S+/.test(e)) return Pt;
    if (/https:\/\/(www.)?samoletplus.ru\/\S+/.test(e)) return Lt;
    if (/https:\/\/(www.)?sibdom.ru\/\S+/.test(e)) return Dt;
    if (/https:\/\/(www.)?tvoyadres.ru\/\S+/.test(e)) return yt;
    if (/https:\/\/(www.)?upn.ru\/\S+/.test(e)) return bt;
    if (/https:\/\/(www.)?realty.ya.ru\/\S+/.test(e)) return wt;
}
async function Ge() {
    let e = await chrome.storage.local.get(),
        t = e[xs],
        r = e[Fs],
        i = t;
    return (
        (!t || !r || Date.now() >= r + Ta) && ((i = await bs()), await Oa(i)),
        i
    );
}
async function Oa(e) {
    (await chrome.storage.local.set({ [xs]: e }),
        await chrome.storage.local.set({ [Fs]: Date.now() }));
}
function ga(e) {
    let t = `\u0412\u0430\u0448\u0430 \u0432\u0435\u0440\u0441\u0438\u044F \u043F\u043E\u043C\u043E\u0449\u043D\u0438\u043A\u0430 \u0443\u0441\u0442\u0430\u0440\u0435\u043B\u0430! \u0423\u0441\u0442\u0430\u043D\u043E\u0432\u0438\u0442\u0435 \u0430\u043A\u0442\u0443\u0430\u043B\u044C\u043D\u0443\u044E \u0432\u0435\u0440\u0441\u0438\u044E: ${e}`;
    (chrome.action.setBadgeBackgroundColor({ color: "black" }),
        chrome.action.setBadgeText({ text: "\u26D4" }),
        chrome.action.disable(),
        chrome.action.setTitle({ title: t }),
        chrome.notifications.create({
            title: "\u041F\u043E\u043C\u043E\u0449\u043D\u0438\u043A Ocenka.Mobi",
            message: t,
            type: "basic",
            iconUrl: "images/icon-32.png",
            priority: 0,
        }));
}
