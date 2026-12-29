Last updated: 2026-12-02

# مكتبة cookiecutter للغة APL

قوالب المشاريع. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cookiecutter`.

## التثبيت

```
عمار مكتبة تحميل cookiecutter
```

أو من داخل مشروعك:

```apl
استورد cookiecutter
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cookiecutter`، فلازم تكون متسطبة:

```
pip install cookiecutter
```

## الكلمات اللي بتضيفها

**98 عنصراً عربياً** (الدوال: 84، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوكي_كتر_إعداد_جلب_إعداد` | `cookiecutter.config.get_config` | دالة |
| `كوكي_كتر_إعداد_جلب_وسير_إعداد` | `cookiecutter.config.get_user_config` | دالة |
| `كوكي_كتر_إعداد_ميرج_كونفيجس` | `cookiecutter.config.merge_configs` | دالة |
| `كوكي_كتر_برومبت_اقرأ_ريبو_باسورد` | `cookiecutter.prompt.read_repo_password` | دالة |
| `كوكي_كتر_برومبت_اقرأ_وسير_تشويك` | `cookiecutter.prompt.read_user_choice` | دالة |
| `كوكي_كتر_برومبت_اقرأ_وسير_فاريابل` | `cookiecutter.prompt.read_user_variable` | دالة |
| `كوكي_كتر_برومبت_اقرأ_وسير_قاموس` | `cookiecutter.prompt.read_user_dict` | دالة |
| `كوكي_كتر_برومبت_اقرأ_وسير_يس_نو` | `cookiecutter.prompt.read_user_yes_no` | دالة |
| `كوكي_كتر_برومبت_بروسيس_جسون` | `cookiecutter.prompt.process_json` | دالة |
| `كوكي_كتر_برومبت_برومبت_اند_احذف` | `cookiecutter.prompt.prompt_and_delete` | دالة |
| `كوكي_كتر_برومبت_برومبت_تشويك_فور_إعداد` | `cookiecutter.prompt.prompt_choice_for_config` | دالة |
| `كوكي_كتر_برومبت_برومبت_تشويك_فور_تيمبلات` | `cookiecutter.prompt.prompt_choice_for_template` | دالة |
| `كوكي_كتر_برومبت_برومبت_فور_إعداد` | `cookiecutter.prompt.prompt_for_config` | دالة |
| `كوكي_كتر_برومبت_تشوس_نيستيد_تيمبلات` | `cookiecutter.prompt.choose_nested_template` | دالة |
| `كوكي_كتر_برومبت_جسون_برومبت` | `cookiecutter.prompt.JsonPrompt` | دالة |
| `كوكي_كتر_برومبت_جسون_برومبت_بروسيس_ريسبونس` | `cookiecutter.prompt.JsonPrompt.process_response` | دالة |
| `كوكي_كتر_برومبت_ريندير_فاريابل` | `cookiecutter.prompt.render_variable` | دالة |
| `كوكي_كتر_برومبت_يس_نو_برومبت` | `cookiecutter.prompt.YesNoPrompt` | دالة |
| `كوكي_كتر_برومبت_يس_نو_برومبت_بروسيس_ريسبونس` | `cookiecutter.prompt.YesNoPrompt.process_response` | دالة |
| `كوكي_كتر_جد_جد_تيمبلات` | `cookiecutter.find.find_template` | دالة |
| `كوكي_كتر_جينيرات_ابلي_وفيروريتيس_إلى_كونتيكست` | `cookiecutter.generate.apply_overwrites_to_context` | دالة |
| `كوكي_كتر_جينيرات_جينيرات_فيليس` | `cookiecutter.generate.generate_files` | دالة |
| `كوكي_كتر_جينيرات_جينيرات_كونتيكست` | `cookiecutter.generate.generate_context` | دالة |
| `كوكي_كتر_جينيرات_جينيرات_ملف` | `cookiecutter.generate.generate_file` | دالة |
| `كوكي_كتر_جينيرات_ريندير_اند_إنشاء_دير` | `cookiecutter.generate.render_and_create_dir` | دالة |
| `كوكي_كتر_جينيرات_يس_انسخ_فقط_مسار` | `cookiecutter.generate.is_copy_only_path` | دالة |
| `كوكي_كتر_ريبلي_جلب_ملف_اسم` | `cookiecutter.replay.get_file_name` | دالة |
| `كوكي_كتر_ريبلي_حمّل` | `cookiecutter.replay.load` | دالة |
| `كوكي_كتر_ريبلي_فرّغ` | `cookiecutter.replay.dump` | دالة |
| `كوكي_كتر_ريبوسيتوري_ديتيرمين_ريبو_دير` | `cookiecutter.repository.determine_repo_dir` | دالة |
| `كوكي_كتر_ريبوسيتوري_ريبوسيتوري_يملك_كوكيكوتير_جسون` | `cookiecutter.repository.repository_has_cookiecutter_json` | دالة |
| `كوكي_كتر_ريبوسيتوري_يس_اضمم_ملف` | `cookiecutter.repository.is_zip_file` | دالة |
| `كوكي_كتر_ريبوسيتوري_يس_ريبو_ورل` | `cookiecutter.repository.is_repo_url` | دالة |
| `كوكي_كتر_ريبوسيتوري_يكسباند_ابريفياتيونس` | `cookiecutter.repository.expand_abbreviations` | دالة |
| `كوكي_كتر_زيبفيل_فك_الضم` | `cookiecutter.zipfile.unzip` | دالة |
| `كوكي_كتر_سجل_كونفيجور_لوجير` | `cookiecutter.log.configure_logger` | دالة |
| `كوكي_كتر_فكس_كلون` | `cookiecutter.vcs.clone` | دالة |
| `كوكي_كتر_فكس_يدينتيفي_ريبو` | `cookiecutter.vcs.identify_repo` | دالة |
| `كوكي_كتر_فكس_يس_فكس_ينستاليد` | `cookiecutter.vcs.is_vcs_installed` | دالة |
| `كوكي_كتر_كلي_فاليدات_يكسترا_كونتيكست` | `cookiecutter.cli.validate_extra_context` | دالة |
| `كوكي_كتر_كلي_فيرسيون_مسج` | `cookiecutter.cli.version_msg` | دالة |
| `كوكي_كتر_كلي_قائمة_ينستاليد_تيمبلاتيس` | `cookiecutter.cli.list_installed_templates` | دالة |
| `كوكي_كتر_مين_كوكيكوتير` | `cookiecutter.main.cookiecutter` | دالة |
| `كوكي_كتر_هوكس_جد_هوك` | `cookiecutter.hooks.find_hook` | دالة |
| `كوكي_كتر_هوكس_شغّل_بر_برومبت_هوك` | `cookiecutter.hooks.run_pre_prompt_hook` | دالة |
| `كوكي_كتر_هوكس_شغّل_سكريبت` | `cookiecutter.hooks.run_script` | دالة |
| `كوكي_كتر_هوكس_شغّل_سكريبت_ويث_كونتيكست` | `cookiecutter.hooks.run_script_with_context` | دالة |
| `كوكي_كتر_هوكس_شغّل_هوك` | `cookiecutter.hooks.run_hook` | دالة |
| `كوكي_كتر_هوكس_شغّل_هوك_فروم_ريبو_دير` | `cookiecutter.hooks.run_hook_from_repo_dir` | دالة |
| `كوكي_كتر_هوكس_فاليد_هوك` | `cookiecutter.hooks.valid_hook` | دالة |
| `كوكي_كتر_وتيلس_إنشاء_تمب_ريبو_دير` | `cookiecutter.utils.create_tmp_repo_dir` | دالة |
| `كوكي_كتر_وتيلس_إنشاء_ينف_ويث_كونتيكست` | `cookiecutter.utils.create_env_with_context` | دالة |
| `كوكي_كتر_وتيلس_رمتري` | `cookiecutter.utils.rmtree` | دالة |
| `كوكي_كتر_وتيلس_سيمبل_صفّي` | `cookiecutter.utils.simple_filter` | دالة |
| `كوكي_كتر_وتيلس_فورك_احذف` | `cookiecutter.utils.force_delete` | دالة |
| `كوكي_كتر_وتيلس_ماك_سور_مسار_يكسيستس` | `cookiecutter.utils.make_sure_path_exists` | دالة |
| `كوكي_كتر_وتيلس_ماك_يكسيكوتابل` | `cookiecutter.utils.make_executable` | دالة |
| `كوكي_كتر_وتيلس_ورك_ين` | `cookiecutter.utils.work_in` | دالة |
| `كوكي_كتر_يكستينسيونس_UUID_يكستينسيون` | `cookiecutter.extensions.UUIDExtension` | دالة |
| `كوكي_كتر_يكستينسيونس_جسونيفي_يكستينسيون` | `cookiecutter.extensions.JsonifyExtension` | دالة |
| `كوكي_كتر_يكستينسيونس_سلوجيفي_يكستينسيون` | `cookiecutter.extensions.SlugifyExtension` | دالة |
| `كوكي_كتر_يكستينسيونس_عشوائي_نص_يكستينسيون` | `cookiecutter.extensions.RandomStringExtension` | دالة |
| `كوكي_كتر_يكستينسيونس_وقت_يكستينسيون` | `cookiecutter.extensions.TimeExtension` | دالة |
| `كوكي_كتر_يكستينسيونس_وقت_يكستينسيون_بارس` | `cookiecutter.extensions.TimeExtension.parse` | دالة |
| `كوكي_كتر_يكسيبتيونس_VCS_نوت_ينستاليد` | `cookiecutter.exceptions.VCSNotInstalled` | دالة |
| `كوكي_كتر_يكسيبتيونس_إعداد_دويس_نوت_يكسيست_استثناء` | `cookiecutter.exceptions.ConfigDoesNotExistException` | دالة |
| `كوكي_كتر_يكسيبتيونس_اوتبوت_دير_يكسيستس_استثناء` | `cookiecutter.exceptions.OutputDirExistsException` | دالة |
| `كوكي_كتر_يكسيبتيونس_ريبوسيتوري_كلون_فيليد` | `cookiecutter.exceptions.RepositoryCloneFailed` | دالة |
| `كوكي_كتر_يكسيبتيونس_ريبوسيتوري_نوت_فاوند` | `cookiecutter.exceptions.RepositoryNotFound` | دالة |
| `كوكي_كتر_يكسيبتيونس_فيليد_هوك_استثناء` | `cookiecutter.exceptions.FailedHookException` | دالة |
| `كوكي_كتر_يكسيبتيونس_كوكيكوتير_استثناء` | `cookiecutter.exceptions.CookiecutterException` | دالة |
| `كوكي_كتر_يكسيبتيونس_كونتيكست_ديكودينج_استثناء` | `cookiecutter.exceptions.ContextDecodingException` | دالة |
| `كوكي_كتر_يكسيبتيونس_ميسينج_بروجيكت_دير` | `cookiecutter.exceptions.MissingProjectDir` | دالة |
| `كوكي_كتر_يكسيبتيونس_نون_تيمبلاتيد_ينبوت_دير_استثناء` | `cookiecutter.exceptions.NonTemplatedInputDirException` | دالة |
| `كوكي_كتر_يكسيبتيونس_ونديفينيد_فاريابل_ين_تيمبلات` | `cookiecutter.exceptions.UndefinedVariableInTemplate` | دالة |
| `كوكي_كتر_يكسيبتيونس_ونكنون_تيمبلات_دير_استثناء` | `cookiecutter.exceptions.UnknownTemplateDirException` | دالة |
| `كوكي_كتر_يكسيبتيونس_ونكنون_ريبو_نوع` | `cookiecutter.exceptions.UnknownRepoType` | دالة |
| `كوكي_كتر_يكسيبتيونس_ونكنون_يكستينسيون` | `cookiecutter.exceptions.UnknownExtension` | دالة |
| `كوكي_كتر_يكسيبتيونس_يمبتي_دير_اسم_استثناء` | `cookiecutter.exceptions.EmptyDirNameException` | دالة |
| `كوكي_كتر_يكسيبتيونس_ينفاليد_اضمم_ريبوسيتوري` | `cookiecutter.exceptions.InvalidZipRepository` | دالة |
| `كوكي_كتر_يكسيبتيونس_ينفاليد_كونفيجوراتيون` | `cookiecutter.exceptions.InvalidConfiguration` | دالة |
| `كوكي_كتر_يكسيبتيونس_ينفاليد_نمط_استثناء` | `cookiecutter.exceptions.InvalidModeException` | دالة |
| `كوكي_كتر_ينفيرونمينت_صارم_ينفيرونمينت` | `cookiecutter.environment.StrictEnvironment` | دالة |
| `كوكي_كتر_ينفيرونمينت_يكستينسيون_لودير_ميكسين` | `cookiecutter.environment.ExtensionLoaderMixin` | دالة |
| `كوكي_كتر_إعداد_TYPE_تشيكينج` | `cookiecutter.config.TYPE_CHECKING` | ثابت |
| `كوكي_كتر_إعداد_USER_إعداد_PATH` | `cookiecutter.config.USER_CONFIG_PATH` | ثابت |
| `كوكي_كتر_برومبت_TYPE_تشيكينج` | `cookiecutter.prompt.TYPE_CHECKING` | ثابت |
| `كوكي_كتر_برومبت_افتراضي_ديسبلي` | `cookiecutter.prompt.DEFAULT_DISPLAY` | ثابت |
| `كوكي_كتر_جد_TYPE_تشيكينج` | `cookiecutter.find.TYPE_CHECKING` | ثابت |
| `كوكي_كتر_ريبلي_TYPE_تشيكينج` | `cookiecutter.replay.TYPE_CHECKING` | ثابت |
| `كوكي_كتر_ريبوسيتوري_TYPE_تشيكينج` | `cookiecutter.repository.TYPE_CHECKING` | ثابت |
| `كوكي_كتر_فكس_TYPE_تشيكينج` | `cookiecutter.vcs.TYPE_CHECKING` | ثابت |
| `كوكي_كتر_كلي_TYPE_تشيكينج` | `cookiecutter.cli.TYPE_CHECKING` | ثابت |
| `كوكي_كتر_هوكس_EXIT_سوكسيس` | `cookiecutter.hooks.EXIT_SUCCESS` | ثابت |
| `كوكي_كتر_وتيلس_TYPE_تشيكينج` | `cookiecutter.utils.TYPE_CHECKING` | ثابت |
| `كوكي_كتر_يكستينسيونس_TYPE_تشيكينج` | `cookiecutter.extensions.TYPE_CHECKING` | ثابت |
| `كوكي_كتر_يكستينسيونس_افتراضي_سيباراتور` | `cookiecutter.extensions.DEFAULT_SEPARATOR` | ثابت |
| `كوكي_كتر_يكسيبتيونس_TYPE_تشيكينج` | `cookiecutter.exceptions.TYPE_CHECKING` | ثابت |
