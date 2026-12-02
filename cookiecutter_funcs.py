"""مولّد تلقائياً — مكتبة cookiecutter لـ APL.

قوالب المشاريع.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cookiecutter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COOKIECUTTER_FUNCS = {
    "كوكي_كتر_إعداد_جلب_إعداد": "cookiecutter.config.get_config",
    "كوكي_كتر_إعداد_جلب_وسير_إعداد": "cookiecutter.config.get_user_config",
    "كوكي_كتر_إعداد_ميرج_كونفيجس": "cookiecutter.config.merge_configs",
    "كوكي_كتر_برومبت_اقرأ_ريبو_باسورد": "cookiecutter.prompt.read_repo_password",
    "كوكي_كتر_برومبت_اقرأ_وسير_تشويك": "cookiecutter.prompt.read_user_choice",
    "كوكي_كتر_برومبت_اقرأ_وسير_فاريابل": "cookiecutter.prompt.read_user_variable",
    "كوكي_كتر_برومبت_اقرأ_وسير_قاموس": "cookiecutter.prompt.read_user_dict",
    "كوكي_كتر_برومبت_اقرأ_وسير_يس_نو": "cookiecutter.prompt.read_user_yes_no",
    "كوكي_كتر_برومبت_بروسيس_جسون": "cookiecutter.prompt.process_json",
    "كوكي_كتر_برومبت_برومبت_اند_احذف": "cookiecutter.prompt.prompt_and_delete",
    "كوكي_كتر_برومبت_برومبت_تشويك_فور_إعداد": "cookiecutter.prompt.prompt_choice_for_config",
    "كوكي_كتر_برومبت_برومبت_تشويك_فور_تيمبلات": "cookiecutter.prompt.prompt_choice_for_template",
    "كوكي_كتر_برومبت_برومبت_فور_إعداد": "cookiecutter.prompt.prompt_for_config",
    "كوكي_كتر_برومبت_تشوس_نيستيد_تيمبلات": "cookiecutter.prompt.choose_nested_template",
    "كوكي_كتر_برومبت_جسون_برومبت": "cookiecutter.prompt.JsonPrompt",
    "كوكي_كتر_برومبت_جسون_برومبت_بروسيس_ريسبونس": "cookiecutter.prompt.JsonPrompt.process_response",
    "كوكي_كتر_برومبت_ريندير_فاريابل": "cookiecutter.prompt.render_variable",
    "كوكي_كتر_برومبت_يس_نو_برومبت": "cookiecutter.prompt.YesNoPrompt",
    "كوكي_كتر_برومبت_يس_نو_برومبت_بروسيس_ريسبونس": "cookiecutter.prompt.YesNoPrompt.process_response",
    "كوكي_كتر_جد_جد_تيمبلات": "cookiecutter.find.find_template",
    "كوكي_كتر_جينيرات_ابلي_وفيروريتيس_إلى_كونتيكست": "cookiecutter.generate.apply_overwrites_to_context",
    "كوكي_كتر_جينيرات_جينيرات_فيليس": "cookiecutter.generate.generate_files",
    "كوكي_كتر_جينيرات_جينيرات_كونتيكست": "cookiecutter.generate.generate_context",
    "كوكي_كتر_جينيرات_جينيرات_ملف": "cookiecutter.generate.generate_file",
    "كوكي_كتر_جينيرات_ريندير_اند_إنشاء_دير": "cookiecutter.generate.render_and_create_dir",
    "كوكي_كتر_جينيرات_يس_انسخ_فقط_مسار": "cookiecutter.generate.is_copy_only_path",
    "كوكي_كتر_ريبلي_جلب_ملف_اسم": "cookiecutter.replay.get_file_name",
    "كوكي_كتر_ريبلي_حمّل": "cookiecutter.replay.load",
    "كوكي_كتر_ريبلي_فرّغ": "cookiecutter.replay.dump",
    "كوكي_كتر_ريبوسيتوري_ديتيرمين_ريبو_دير": "cookiecutter.repository.determine_repo_dir",
    "كوكي_كتر_ريبوسيتوري_ريبوسيتوري_يملك_كوكيكوتير_جسون": "cookiecutter.repository.repository_has_cookiecutter_json",
    "كوكي_كتر_ريبوسيتوري_يس_اضمم_ملف": "cookiecutter.repository.is_zip_file",
    "كوكي_كتر_ريبوسيتوري_يس_ريبو_ورل": "cookiecutter.repository.is_repo_url",
    "كوكي_كتر_ريبوسيتوري_يكسباند_ابريفياتيونس": "cookiecutter.repository.expand_abbreviations",
    "كوكي_كتر_زيبفيل_فك_الضم": "cookiecutter.zipfile.unzip",
    "كوكي_كتر_سجل_كونفيجور_لوجير": "cookiecutter.log.configure_logger",
    "كوكي_كتر_فكس_كلون": "cookiecutter.vcs.clone",
    "كوكي_كتر_فكس_يدينتيفي_ريبو": "cookiecutter.vcs.identify_repo",
    "كوكي_كتر_فكس_يس_فكس_ينستاليد": "cookiecutter.vcs.is_vcs_installed",
    "كوكي_كتر_كلي_فاليدات_يكسترا_كونتيكست": "cookiecutter.cli.validate_extra_context",
    "كوكي_كتر_كلي_فيرسيون_مسج": "cookiecutter.cli.version_msg",
    "كوكي_كتر_كلي_قائمة_ينستاليد_تيمبلاتيس": "cookiecutter.cli.list_installed_templates",
    "كوكي_كتر_مين_كوكيكوتير": "cookiecutter.main.cookiecutter",
    "كوكي_كتر_هوكس_جد_هوك": "cookiecutter.hooks.find_hook",
    "كوكي_كتر_هوكس_شغّل_بر_برومبت_هوك": "cookiecutter.hooks.run_pre_prompt_hook",
    "كوكي_كتر_هوكس_شغّل_سكريبت": "cookiecutter.hooks.run_script",
    "كوكي_كتر_هوكس_شغّل_سكريبت_ويث_كونتيكست": "cookiecutter.hooks.run_script_with_context",
    "كوكي_كتر_هوكس_شغّل_هوك": "cookiecutter.hooks.run_hook",
    "كوكي_كتر_هوكس_شغّل_هوك_فروم_ريبو_دير": "cookiecutter.hooks.run_hook_from_repo_dir",
    "كوكي_كتر_هوكس_فاليد_هوك": "cookiecutter.hooks.valid_hook",
    "كوكي_كتر_وتيلس_إنشاء_تمب_ريبو_دير": "cookiecutter.utils.create_tmp_repo_dir",
    "كوكي_كتر_وتيلس_إنشاء_ينف_ويث_كونتيكست": "cookiecutter.utils.create_env_with_context",
    "كوكي_كتر_وتيلس_رمتري": "cookiecutter.utils.rmtree",
    "كوكي_كتر_وتيلس_سيمبل_صفّي": "cookiecutter.utils.simple_filter",
    "كوكي_كتر_وتيلس_فورك_احذف": "cookiecutter.utils.force_delete",
    "كوكي_كتر_وتيلس_ماك_سور_مسار_يكسيستس": "cookiecutter.utils.make_sure_path_exists",
    "كوكي_كتر_وتيلس_ماك_يكسيكوتابل": "cookiecutter.utils.make_executable",
    "كوكي_كتر_وتيلس_ورك_ين": "cookiecutter.utils.work_in",
    "كوكي_كتر_يكستينسيونس_UUID_يكستينسيون": "cookiecutter.extensions.UUIDExtension",
    "كوكي_كتر_يكستينسيونس_جسونيفي_يكستينسيون": "cookiecutter.extensions.JsonifyExtension",
    "كوكي_كتر_يكستينسيونس_سلوجيفي_يكستينسيون": "cookiecutter.extensions.SlugifyExtension",
    "كوكي_كتر_يكستينسيونس_عشوائي_نص_يكستينسيون": "cookiecutter.extensions.RandomStringExtension",
    "كوكي_كتر_يكستينسيونس_وقت_يكستينسيون": "cookiecutter.extensions.TimeExtension",
    "كوكي_كتر_يكستينسيونس_وقت_يكستينسيون_بارس": "cookiecutter.extensions.TimeExtension.parse",
    "كوكي_كتر_يكسيبتيونس_VCS_نوت_ينستاليد": "cookiecutter.exceptions.VCSNotInstalled",
    "كوكي_كتر_يكسيبتيونس_إعداد_دويس_نوت_يكسيست_استثناء": "cookiecutter.exceptions.ConfigDoesNotExistException",
    "كوكي_كتر_يكسيبتيونس_اوتبوت_دير_يكسيستس_استثناء": "cookiecutter.exceptions.OutputDirExistsException",
    "كوكي_كتر_يكسيبتيونس_ريبوسيتوري_كلون_فيليد": "cookiecutter.exceptions.RepositoryCloneFailed",
    "كوكي_كتر_يكسيبتيونس_ريبوسيتوري_نوت_فاوند": "cookiecutter.exceptions.RepositoryNotFound",
    "كوكي_كتر_يكسيبتيونس_فيليد_هوك_استثناء": "cookiecutter.exceptions.FailedHookException",
    "كوكي_كتر_يكسيبتيونس_كوكيكوتير_استثناء": "cookiecutter.exceptions.CookiecutterException",
    "كوكي_كتر_يكسيبتيونس_كونتيكست_ديكودينج_استثناء": "cookiecutter.exceptions.ContextDecodingException",
    "كوكي_كتر_يكسيبتيونس_ميسينج_بروجيكت_دير": "cookiecutter.exceptions.MissingProjectDir",
    "كوكي_كتر_يكسيبتيونس_نون_تيمبلاتيد_ينبوت_دير_استثناء": "cookiecutter.exceptions.NonTemplatedInputDirException",
    "كوكي_كتر_يكسيبتيونس_ونديفينيد_فاريابل_ين_تيمبلات": "cookiecutter.exceptions.UndefinedVariableInTemplate",
    "كوكي_كتر_يكسيبتيونس_ونكنون_تيمبلات_دير_استثناء": "cookiecutter.exceptions.UnknownTemplateDirException",
    "كوكي_كتر_يكسيبتيونس_ونكنون_ريبو_نوع": "cookiecutter.exceptions.UnknownRepoType",
    "كوكي_كتر_يكسيبتيونس_ونكنون_يكستينسيون": "cookiecutter.exceptions.UnknownExtension",
    "كوكي_كتر_يكسيبتيونس_يمبتي_دير_اسم_استثناء": "cookiecutter.exceptions.EmptyDirNameException",
    "كوكي_كتر_يكسيبتيونس_ينفاليد_اضمم_ريبوسيتوري": "cookiecutter.exceptions.InvalidZipRepository",
    "كوكي_كتر_يكسيبتيونس_ينفاليد_كونفيجوراتيون": "cookiecutter.exceptions.InvalidConfiguration",
    "كوكي_كتر_يكسيبتيونس_ينفاليد_نمط_استثناء": "cookiecutter.exceptions.InvalidModeException",
    "كوكي_كتر_ينفيرونمينت_صارم_ينفيرونمينت": "cookiecutter.environment.StrictEnvironment",
    "كوكي_كتر_ينفيرونمينت_يكستينسيون_لودير_ميكسين": "cookiecutter.environment.ExtensionLoaderMixin",
}

COOKIECUTTER_CONSTS = {
    "كوكي_كتر_إعداد_TYPE_تشيكينج": "cookiecutter.config.TYPE_CHECKING",
    "كوكي_كتر_إعداد_USER_إعداد_PATH": "cookiecutter.config.USER_CONFIG_PATH",
    "كوكي_كتر_برومبت_TYPE_تشيكينج": "cookiecutter.prompt.TYPE_CHECKING",
    "كوكي_كتر_برومبت_افتراضي_ديسبلي": "cookiecutter.prompt.DEFAULT_DISPLAY",
    "كوكي_كتر_جد_TYPE_تشيكينج": "cookiecutter.find.TYPE_CHECKING",
    "كوكي_كتر_ريبلي_TYPE_تشيكينج": "cookiecutter.replay.TYPE_CHECKING",
    "كوكي_كتر_ريبوسيتوري_TYPE_تشيكينج": "cookiecutter.repository.TYPE_CHECKING",
    "كوكي_كتر_فكس_TYPE_تشيكينج": "cookiecutter.vcs.TYPE_CHECKING",
    "كوكي_كتر_كلي_TYPE_تشيكينج": "cookiecutter.cli.TYPE_CHECKING",
    "كوكي_كتر_هوكس_EXIT_سوكسيس": "cookiecutter.hooks.EXIT_SUCCESS",
    "كوكي_كتر_وتيلس_TYPE_تشيكينج": "cookiecutter.utils.TYPE_CHECKING",
    "كوكي_كتر_يكستينسيونس_TYPE_تشيكينج": "cookiecutter.extensions.TYPE_CHECKING",
    "كوكي_كتر_يكستينسيونس_افتراضي_سيباراتور": "cookiecutter.extensions.DEFAULT_SEPARATOR",
    "كوكي_كتر_يكسيبتيونس_TYPE_تشيكينج": "cookiecutter.exceptions.TYPE_CHECKING",
}

IMPORT_MODULES = ['cookiecutter', 'cookiecutter.cli', 'cookiecutter.config', 'cookiecutter.environment', 'cookiecutter.exceptions', 'cookiecutter.extensions', 'cookiecutter.find', 'cookiecutter.generate', 'cookiecutter.hooks', 'cookiecutter.log', 'cookiecutter.main', 'cookiecutter.prompt', 'cookiecutter.replay', 'cookiecutter.repository', 'cookiecutter.utils', 'cookiecutter.vcs', 'cookiecutter.zipfile']
IMPORT_CHECK = r"(?<![\w.])(?:cookiecutter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COOKIECUTTER_HELP = [
    "# cookiecutter - قوالب المشاريع",
]

_COOKIECUTTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cookiecutter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COOKIECUTTER_CONSTS:
        return COOKIECUTTER_CONSTS[word]
    if word in COOKIECUTTER_FUNCS:
        return COOKIECUTTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COOKIECUTTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COOKIECUTTER_TOKEN.sub(_cookiecutter_replace, text)
