Last updated: 2026-12-07

# مكتبة hier_config للغة APL

مكتبة hier_config للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hier_config`.

## التثبيت

```
عمار مكتبة تحميل hier_config
```

أو من داخل مشروعك:

```apl
استورد hier_config
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hier_config`، فلازم تكون متسطبة:

```
pip install hier-config
```

## الكلمات اللي بتضيفها

**181 عنصراً عربياً** (الدوال: 147، الثوابت: 34).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هير_إعداد_بلاتفورمس_اروبا_اوسكس_دريفير_H_إعداد_دريفير_اروبا_AOSCX` | `hier_config.platforms.aruba_aoscx.driver.HConfigDriverArubaAOSCX` | دالة |
| `هير_إعداد_بلاتفورمس_اروبا_اوسكس_دريفير_قسّم_ينتيرفاك_فلان_ترونك_الويد` | `hier_config.platforms.aruba_aoscx.driver.split_interface_vlan_trunk_allowed` | دالة |
| `هير_إعداد_بلاتفورمس_اروبا_اوسكس_عرض_H_إعداد_عرض_اروبا_AOSCX` | `hier_config.platforms.aruba_aoscx.view.HConfigViewArubaAOSCX` | دالة |
| `هير_إعداد_بلاتفورمس_اروبا_اوسكس_عرض_إعداد_عرض_ينتيرفاك_اروبا_AOSCX` | `hier_config.platforms.aruba_aoscx.view.ConfigViewInterfaceArubaAOSCX` | دالة |
| `هير_إعداد_بلاتفورمس_اريستا_يوس_دريفير_H_إعداد_دريفير_اريستا_EOS` | `hier_config.platforms.arista_eos.driver.HConfigDriverAristaEOS` | دالة |
| `هير_إعداد_بلاتفورمس_اريستا_يوس_عرض_H_إعداد_عرض_اريستا_EOS` | `hier_config.platforms.arista_eos.view.HConfigViewAristaEOS` | دالة |
| `هير_إعداد_بلاتفورمس_اريستا_يوس_عرض_إعداد_عرض_ينتيرفاك_اريستا_EOS` | `hier_config.platforms.arista_eos.view.ConfigViewInterfaceAristaEOS` | دالة |
| `هير_إعداد_بلاتفورمس_جونيبير_جونوس_دريفير_H_إعداد_دريفير_جونيبير_JUNOS` | `hier_config.platforms.juniper_junos.driver.HConfigDriverJuniperJUNOS` | دالة |
| `هير_إعداد_بلاتفورمس_جونيبير_جونوس_دريفير_H_إعداد_دريفير_جونيبير_JUNOS_إعداد_بريبروسيسور` | `hier_config.platforms.juniper_junos.driver.HConfigDriverJuniperJUNOS.config_preprocessor` | دالة |
| `هير_إعداد_بلاتفورمس_جينيريك_دريفير_H_إعداد_دريفير_جينيريك` | `hier_config.platforms.generic.driver.HConfigDriverGeneric` | دالة |
| `هير_إعداد_بلاتفورمس_دريفير_أساس_H_إعداد_دريفير_أساس` | `hier_config.platforms.driver_base.HConfigDriverBase` | دالة |
| `هير_إعداد_بلاتفورمس_دريفير_أساس_H_إعداد_دريفير_أساس_إعداد_بريبروسيسور` | `hier_config.platforms.driver_base.HConfigDriverBase.config_preprocessor` | دالة |
| `هير_إعداد_بلاتفورمس_دريفير_أساس_H_إعداد_دريفير_روليس` | `hier_config.platforms.driver_base.HConfigDriverRules` | دالة |
| `هير_إعداد_بلاتفورمس_دريفير_أساس_H_إعداد_دريفير_روليس_كل_نيجاتيون_روليس` | `hier_config.platforms.driver_base.HConfigDriverRules.all_negation_rules` | دالة |
| `هير_إعداد_بلاتفورمس_دريفير_أساس_امسح_روليس_ذاكرة_مؤقتة` | `hier_config.platforms.driver_base.clear_rules_cache` | دالة |
| `هير_إعداد_بلاتفورمس_دريفير_أساس_حمّل_بلاتفورم_روليس` | `hier_config.platforms.driver_base.load_platform_rules` | دالة |
| `هير_إعداد_بلاتفورمس_دريفير_أساس_رونس_ين_كور` | `hier_config.platforms.driver_base.runs_in_core` | دالة |
| `هير_إعداد_بلاتفورمس_دريفير_أساس_كور_ونيد` | `hier_config.platforms.driver_base.core_owned` | دالة |
| `هير_إعداد_بلاتفورمس_روكوس_فاستيرون_دريفير_H_إعداد_دريفير_روكوس_فاست_يرون` | `hier_config.platforms.ruckus_fastiron.driver.HConfigDriverRuckusFastIron` | دالة |
| `هير_إعداد_بلاتفورمس_روكوس_فاستيرون_فونكتيونس_فاستيرون_يكسباند_بورتس` | `hier_config.platforms.ruckus_fastiron.functions.fastiron_expand_ports` | دالة |
| `هير_إعداد_بلاتفورمس_سيسكو_كسر_دريفير_H_إعداد_دريفير_سيسكو_IOSXR` | `hier_config.platforms.cisco_xr.driver.HConfigDriverCiscoIOSXR` | دالة |
| `هير_إعداد_بلاتفورمس_سيسكو_كسر_دريفير_فيكسوب_كسر_كومينتس` | `hier_config.platforms.cisco_xr.driver.fixup_xr_comments` | دالة |
| `هير_إعداد_بلاتفورمس_سيسكو_كسر_عرض_H_إعداد_عرض_سيسكو_IOSXR` | `hier_config.platforms.cisco_xr.view.HConfigViewCiscoIOSXR` | دالة |
| `هير_إعداد_بلاتفورمس_سيسكو_كسر_عرض_إعداد_عرض_ينتيرفاك_سيسكو_IOSXR` | `hier_config.platforms.cisco_xr.view.ConfigViewInterfaceCiscoIOSXR` | دالة |
| `هير_إعداد_بلاتفورمس_سيسكو_نكسوس_دريفير_H_إعداد_دريفير_سيسكو_NXOS` | `hier_config.platforms.cisco_nxos.driver.HConfigDriverCiscoNXOS` | دالة |
| `هير_إعداد_بلاتفورمس_سيسكو_نكسوس_عرض_H_إعداد_عرض_سيسكو_NXOS` | `hier_config.platforms.cisco_nxos.view.HConfigViewCiscoNXOS` | دالة |
| `هير_إعداد_بلاتفورمس_سيسكو_نكسوس_عرض_إعداد_عرض_ينتيرفاك_سيسكو_NXOS` | `hier_config.platforms.cisco_nxos.view.ConfigViewInterfaceCiscoNXOS` | دالة |
| `هير_إعداد_بلاتفورمس_سيسكو_يوس_دريفير_H_إعداد_دريفير_سيسكو_IOS` | `hier_config.platforms.cisco_ios.driver.HConfigDriverCiscoIOS` | دالة |
| `هير_إعداد_بلاتفورمس_سيسكو_يوس_دريفير_أضف_اكل_تسلسل_أرقام` | `hier_config.platforms.cisco_ios.driver.add_acl_sequence_numbers` | دالة |
| `هير_إعداد_بلاتفورمس_سيسكو_يوس_دريفير_احذف_يبف_4_اكل_ريماركس` | `hier_config.platforms.cisco_ios.driver.remove_ipv4_acl_remarks` | دالة |
| `هير_إعداد_بلاتفورمس_سيسكو_يوس_دريفير_احذف_يبف_6_اكل_تسلسل_أرقام` | `hier_config.platforms.cisco_ios.driver.remove_ipv6_acl_sequence_numbers` | دالة |
| `هير_إعداد_بلاتفورمس_سيسكو_يوس_عرض_H_إعداد_عرض_سيسكو_IOS` | `hier_config.platforms.cisco_ios.view.HConfigViewCiscoIOS` | دالة |
| `هير_إعداد_بلاتفورمس_سيسكو_يوس_عرض_إعداد_عرض_ينتيرفاك_سيسكو_IOS` | `hier_config.platforms.cisco_ios.view.ConfigViewInterfaceCiscoIOS` | دالة |
| `هير_إعداد_بلاتفورمس_عرض_أساس_عرض_ماركير_ميتا` | `hier_config.platforms.view_base.ViewMarkerMeta` | دالة |
| `هير_إعداد_بلاتفورمس_عرض_أساس_ينتيرفاك_NAC_عرض_ميكسين` | `hier_config.platforms.view_base.InterfaceNACViewMixin` | دالة |
| `هير_إعداد_بلاتفورمس_عرض_أساس_ينتيرفاك_بوندل_عرض_ميكسين` | `hier_config.platforms.view_base.InterfaceBundleViewMixin` | دالة |
| `هير_إعداد_بلاتفورمس_عرض_أساس_ينتيرفاك_فلان_عرض_ميكسين` | `hier_config.platforms.view_base.InterfaceVlanViewMixin` | دالة |
| `هير_إعداد_بلاتفورمس_عرض_أساس_ينتيرفاك_فيسيكال_عرض_ميكسين` | `hier_config.platforms.view_base.InterfacePhysicalViewMixin` | دالة |
| `هير_إعداد_بلاتفورمس_فورتينيت_فورتيوس_دريفير_H_إعداد_دريفير_فورتينيت_فورتي_OS` | `hier_config.platforms.fortinet_fortios.driver.HConfigDriverFortinetFortiOS` | دالة |
| `هير_إعداد_بلاتفورمس_فونكتيونس_بارس_يبف_4_ينتيرفاك` | `hier_config.platforms.functions.parse_ipv4_interface` | دالة |
| `هير_إعداد_بلاتفورمس_فونكتيونس_كونفيرت_إلى_ضبط_كوماندس` | `hier_config.platforms.functions.convert_to_set_commands` | دالة |
| `هير_إعداد_بلاتفورمس_فونكتيونس_يكسباند_مدى` | `hier_config.platforms.functions.expand_range` | دالة |
| `هير_إعداد_بلاتفورمس_فيوس_دريفير_H_إعداد_دريفير_VYOS` | `hier_config.platforms.vyos.driver.HConfigDriverVYOS` | دالة |
| `هير_إعداد_بلاتفورمس_فيوس_دريفير_H_إعداد_دريفير_VYOS_إعداد_بريبروسيسور` | `hier_config.platforms.vyos.driver.HConfigDriverVYOS.config_preprocessor` | دالة |
| `هير_إعداد_بلاتفورمس_موديلس_NAC_هوست_نمط` | `hier_config.platforms.models.NACHostMode` | دالة |
| `هير_إعداد_بلاتفورمس_موديلس_ستاك_ميمبير` | `hier_config.platforms.models.StackMember` | دالة |
| `هير_إعداد_بلاتفورمس_موديلس_فلان` | `hier_config.platforms.models.Vlan` | دالة |
| `هير_إعداد_بلاتفورمس_موديلس_ينتيرفاك_دوبليكس` | `hier_config.platforms.models.InterfaceDuplex` | دالة |
| `هير_إعداد_بلاتفورمس_موديلس_ينتيرفاك_دوت_1_ق_نمط` | `hier_config.platforms.models.InterfaceDot1qMode` | دالة |
| `هير_إعداد_بلاتفورمس_نوكيا_سرل_دريفير_H_إعداد_دريفير_نوكيا_SRL` | `hier_config.platforms.nokia_srl.driver.HConfigDriverNokiaSRL` | دالة |
| `هير_إعداد_بلاتفورمس_نوكيا_سرل_دريفير_H_إعداد_دريفير_نوكيا_SRL_إعداد_بريبروسيسور` | `hier_config.platforms.nokia_srl.driver.HConfigDriverNokiaSRL.config_preprocessor` | دالة |
| `هير_إعداد_بلاتفورمس_هب_بروكورف_دريفير_H_إعداد_دريفير_HP_بروكورف` | `hier_config.platforms.hp_procurve.driver.HConfigDriverHPProcurve` | دالة |
| `هير_إعداد_بلاتفورمس_هب_بروكورف_دريفير_فيكسوب_هب_بروكورف_ا_بورت_اكسيس` | `hier_config.platforms.hp_procurve.driver.fixup_hp_procurve_aaa_port_access` | دالة |
| `هير_إعداد_بلاتفورمس_هب_بروكورف_دريفير_فيكسوب_هب_بروكورف_ديفيك_بروفيل` | `hier_config.platforms.hp_procurve.driver.fixup_hp_procurve_device_profile` | دالة |
| `هير_إعداد_بلاتفورمس_هب_بروكورف_دريفير_فيكسوب_هب_بروكورف_فلان` | `hier_config.platforms.hp_procurve.driver.fixup_hp_procurve_vlan` | دالة |
| `هير_إعداد_بلاتفورمس_هب_بروكورف_عرض_H_إعداد_عرض_HP_بروكورف` | `hier_config.platforms.hp_procurve.view.HConfigViewHPProcurve` | دالة |
| `هير_إعداد_بلاتفورمس_هب_بروكورف_عرض_إعداد_عرض_ينتيرفاك_HP_بروكورف` | `hier_config.platforms.hp_procurve.view.ConfigViewInterfaceHPProcurve` | دالة |
| `هير_إعداد_بلاتفورمس_هب_بروكورف_فونكتيونس_هب_بروكورف_يكسباند_مدى` | `hier_config.platforms.hp_procurve.functions.hp_procurve_expand_range` | دالة |
| `هير_إعداد_بلاتفورمس_هب_كوموار_5_دريفير_H_إعداد_دريفير_HP_كوموار_5` | `hier_config.platforms.hp_comware5.driver.HConfigDriverHPComware5` | دالة |
| `هير_إعداد_بلاتفورمس_هواوي_فرب_دريفير_H_إعداد_دريفير_هواوي_فرب` | `hier_config.platforms.huawei_vrp.driver.HConfigDriverHuaweiVrp` | دالة |
| `هير_إعداد_بلاتفورمس_وتيلس_قسّم_فلان_يد_ليستس` | `hier_config.platforms.utils.split_vlan_id_lists` | دالة |
| `هير_إعداد_بلوجينس_ريميدياتيون_بلوجين` | `hier_config.plugins.RemediationPlugin` | دالة |
| `هير_إعداد_بلوجينس_ريميدياتيون_بلوجين_ترانسفورم` | `hier_config.plugins.RemediationPlugin.transform` | دالة |
| `هير_إعداد_تري_الجوريثمس_فوتور_ريبورت` | `hier_config.tree_algorithms.FutureReport` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير` | `hier_config.reporting.RemediationReporter` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_أضف_ريميدياتيون` | `hier_config.reporting.RemediationReporter.add_remediation` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_أضف_ريميدياتيونس` | `hier_config.reporting.RemediationReporter.add_remediations` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_إلى_جسون` | `hier_config.reporting.RemediationReporter.to_json` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_إلى_كسف` | `hier_config.reporting.RemediationReporter.to_csv` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_إلى_ماركدون` | `hier_config.reporting.RemediationReporter.to_markdown` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_إلى_نص` | `hier_config.reporting.RemediationReporter.to_text` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_ابلي_تاج_روليس` | `hier_config.reporting.RemediationReporter.apply_tag_rules` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_جلب_تاج_ديستريبوتيون` | `hier_config.reporting.RemediationReporter.get_tag_distribution` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_جلب_تشانج_ديتيل` | `hier_config.reporting.RemediationReporter.get_change_detail` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_جلب_تشانجيس_حسب_ثريشولد` | `hier_config.reporting.RemediationReporter.get_changes_by_threshold` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_جلب_تشانجيس_ماتشينج` | `hier_config.reporting.RemediationReporter.get_changes_matching` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_جلب_توب_تشانجيس` | `hier_config.reporting.RemediationReporter.get_top_changes` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_جلب_ديفيك_عدد` | `hier_config.reporting.RemediationReporter.get_device_count` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_جلب_كل_تشانجيس` | `hier_config.reporting.RemediationReporter.get_all_changes` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_جلب_يمباكت_ديستريبوتيون` | `hier_config.reporting.RemediationReporter.get_impact_distribution` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_جمّع_حسب_بارينت` | `hier_config.reporting.RemediationReporter.group_by_parent` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_سوماري` | `hier_config.reporting.RemediationReporter.summary` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_سوماري_حسب_تاجس` | `hier_config.reporting.RemediationReporter.summary_by_tags` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_سوماري_نص` | `hier_config.reporting.RemediationReporter.summary_text` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_فروم_ريميدياتيونس` | `hier_config.reporting.RemediationReporter.from_remediations` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_فروم_ميرجيد_إعداد` | `hier_config.reporting.RemediationReporter.from_merged_config` | دالة |
| `هير_إعداد_ريبورتينج_ريميدياتيون_ريبورتير_يكسبورت_كل` | `hier_config.reporting.RemediationReporter.export_all` | دالة |
| `هير_إعداد_ريجيستري_جلب_ريجيستيريد_بلاتفورمس` | `hier_config.registry.get_registered_platforms` | دالة |
| `هير_إعداد_ريجيستري_جلب_هكونفيج_دريفير` | `hier_config.registry.get_hconfig_driver` | دالة |
| `هير_إعداد_ريجيستري_ريجيستير_دريفير` | `hier_config.registry.register_driver` | دالة |
| `هير_إعداد_ريجيستري_ريسولف_دريفير` | `hier_config.registry.resolve_driver` | دالة |
| `هير_إعداد_ريجيستري_ونريجيستير_دريفير` | `hier_config.registry.unregister_driver` | دالة |
| `هير_إعداد_فورماتس_جنمي_ريميدياتيون` | `hier_config.formats.GnmiRemediation` | دالة |
| `هير_إعداد_فورماتس_هكونفيج_إلى_جسون` | `hier_config.formats.hconfig_to_json` | دالة |
| `هير_إعداد_فورماتس_هكونفيج_إلى_جنمي_جسون` | `hier_config.formats.hconfig_to_gnmi_json` | دالة |
| `هير_إعداد_فورماتس_هكونفيج_إلى_كسمل` | `hier_config.formats.hconfig_to_xml` | دالة |
| `هير_إعداد_فورماتس_هكونفيج_إلى_نيتكونف_كسمل` | `hier_config.formats.hconfig_to_netconf_xml` | دالة |
| `هير_إعداد_فورماتس_هكونفيج_فروم_جسون` | `hier_config.formats.hconfig_from_json` | دالة |
| `هير_إعداد_فورماتس_هكونفيج_فروم_كسمل` | `hier_config.formats.hconfig_from_xml` | دالة |
| `هير_إعداد_كونستروكتورس_جلب_هكونفيج` | `hier_config.constructors.get_hconfig` | دالة |
| `هير_إعداد_كونستروكتورس_جلب_هكونفيج_عرض` | `hier_config.constructors.get_hconfig_view` | دالة |
| `هير_إعداد_كونستروكتورس_جلب_هكونفيج_فاست_جينيريك_حمّل` | `hier_config.constructors.get_hconfig_fast_generic_load` | دالة |
| `هير_إعداد_كونستروكتورس_جلب_هكونفيج_فاست_حمّل` | `hier_config.constructors.get_hconfig_fast_load` | دالة |
| `هير_إعداد_كونستروكتورس_جلب_هكونفيج_فروم_فرّغ` | `hier_config.constructors.get_hconfig_from_dump` | دالة |
| `هير_إعداد_كونستروكتورس_هكونفيج_فروم_أسطر` | `hier_config.constructors.hconfig_from_lines` | دالة |
| `هير_إعداد_كونستروكتورس_هكونفيج_فروم_فرّغ` | `hier_config.constructors.hconfig_from_dump` | دالة |
| `هير_إعداد_كونستروكتورس_هكونفيج_فروم_نص` | `hier_config.constructors.hconfig_from_text` | دالة |
| `هير_إعداد_موديلس_أساس_موديل` | `hier_config.models.BaseModel` | دالة |
| `هير_إعداد_موديلس_بارينت_الوس_دوبليكات_تشيلد_رول` | `hier_config.models.ParentAllowsDuplicateChildRule` | دالة |
| `هير_إعداد_موديلس_بلاتفورم` | `hier_config.models.Platform` | دالة |
| `هير_إعداد_موديلس_بير_سطر_سوب_رول` | `hier_config.models.PerLineSubRule` | دالة |
| `هير_إعداد_موديلس_تاج_رول` | `hier_config.models.TagRule` | دالة |
| `هير_إعداد_موديلس_تشانج_ديتيل` | `hier_config.models.ChangeDetail` | دالة |
| `هير_إعداد_موديلس_ريبورت_سوماري` | `hier_config.models.ReportSummary` | دالة |
| `هير_إعداد_موديلس_ريفيرينك_لوكاتيون` | `hier_config.models.ReferenceLocation` | دالة |
| `هير_إعداد_موديلس_سيكتيونال_وفيروريت_رول` | `hier_config.models.SectionalOverwriteRule` | دالة |
| `هير_إعداد_موديلس_سيكتيونال_وفيروريت_نو_نيجات_رول` | `hier_config.models.SectionalOverwriteNoNegateRule` | دالة |
| `هير_إعداد_موديلس_سيكتيونال_يكسيتينج_رول` | `hier_config.models.SectionalExitingRule` | دالة |
| `هير_إعداد_موديلس_طابق_رول` | `hier_config.models.MatchRule` | دالة |
| `هير_إعداد_موديلس_فرّغ` | `hier_config.models.Dump` | دالة |
| `هير_إعداد_موديلس_فرّغ_سطر` | `hier_config.models.DumpLine` | دالة |
| `هير_إعداد_موديلس_فول_نص_سوب_رول` | `hier_config.models.FullTextSubRule` | دالة |
| `هير_إعداد_موديلس_نيجاتيون_افتراضي_وهين_رول` | `hier_config.models.NegationDefaultWhenRule` | دالة |
| `هير_إعداد_موديلس_نيجاتيون_افتراضي_وهين_رول_إلى_نيجاتيون_رول` | `hier_config.models.NegationDefaultWhenRule.to_negation_rule` | دالة |
| `هير_إعداد_موديلس_نيجاتيون_افتراضي_ويث_رول` | `hier_config.models.NegationDefaultWithRule` | دالة |
| `هير_إعداد_موديلس_نيجاتيون_افتراضي_ويث_رول_إلى_نيجاتيون_رول` | `hier_config.models.NegationDefaultWithRule.to_negation_rule` | دالة |
| `هير_إعداد_موديلس_نيجاتيون_رول` | `hier_config.models.NegationRule` | دالة |
| `هير_إعداد_موديلس_نيجاتيون_ستراتيجي` | `hier_config.models.NegationStrategy` | دالة |
| `هير_إعداد_موديلس_نيجاتيون_سوب_رول` | `hier_config.models.NegationSubRule` | دالة |
| `هير_إعداد_موديلس_نيجاتيون_سوب_رول_إلى_نيجاتيون_رول` | `hier_config.models.NegationSubRule.to_negation_rule` | دالة |
| `هير_إعداد_موديلس_ورديرينج_رول` | `hier_config.models.OrderingRule` | دالة |
| `هير_إعداد_موديلس_ونوسيد_وبجيكت_رول` | `hier_config.models.UnusedObjectRule` | دالة |
| `هير_إعداد_موديلس_يديمبوتينت_كوماندس_افويد_رول` | `hier_config.models.IdempotentCommandsAvoidRule` | دالة |
| `هير_إعداد_موديلس_يديمبوتينت_كوماندس_رول` | `hier_config.models.IdempotentCommandsRule` | دالة |
| `هير_إعداد_موديلس_يندينت_ادجوست_رول` | `hier_config.models.IndentAdjustRule` | دالة |
| `هير_إعداد_موديلس_ينستانك` | `hier_config.models.Instance` | دالة |
| `هير_إعداد_وتيلس_اقرأ_نص_فروم_ملف` | `hier_config.utils.read_text_from_file` | دالة |
| `هير_إعداد_وتيلس_حمّل_تاج_روليس` | `hier_config.utils.load_tag_rules` | دالة |
| `هير_إعداد_وتيلس_حمّل_دريفير_روليس` | `hier_config.utils.load_driver_rules` | دالة |
| `هير_إعداد_وتيلس_حمّل_هكونفيج_ف_2_تاجس` | `hier_config.utils.load_hconfig_v2_tags` | دالة |
| `هير_إعداد_وتيلس_حمّل_هكونفيج_ف_2_خيارات` | `hier_config.utils.load_hconfig_v2_options` | دالة |
| `هير_إعداد_وتيلس_حمّل_هكونفيج_ف_2_خيارات_فروم_ملف` | `hier_config.utils.load_hconfig_v2_options_from_file` | دالة |
| `هير_إعداد_وتيلس_حمّل_هير_إعداد_تاجس` | `hier_config.utils.load_hier_config_tags` | دالة |
| `هير_إعداد_وتيلس_هكونفيج_ف_2_وس_ف_3_بلاتفورم_مابير` | `hier_config.utils.hconfig_v2_os_v3_platform_mapper` | دالة |
| `هير_إعداد_وتيلس_هكونفيج_ف_3_بلاتفورم_ف_2_وس_مابير` | `hier_config.utils.hconfig_v3_platform_v2_os_mapper` | دالة |
| `هير_إعداد_يكسيبتيونس_دريفير_نوت_فاوند_خطأ` | `hier_config.exceptions.DriverNotFoundError` | دالة |
| `هير_إعداد_يكسيبتيونس_ينكومباتيبل_دريفير_خطأ` | `hier_config.exceptions.IncompatibleDriverError` | دالة |
| `هير_إعداد_بلاتفورمس_دريفير_أساس_TYPE_تشيكينج` | `hier_config.platforms.driver_base.TYPE_CHECKING` | ثابت |
| `هير_إعداد_بلاتفورمس_روكوس_فاستيرون_دريفير_TYPE_تشيكينج` | `hier_config.platforms.ruckus_fastiron.driver.TYPE_CHECKING` | ثابت |
| `هير_إعداد_بلاتفورمس_عرض_أساس_TYPE_تشيكينج` | `hier_config.platforms.view_base.TYPE_CHECKING` | ثابت |
| `هير_إعداد_بلاتفورمس_موديلس_NAC_هوست_نمط_MULTI_AUTH` | `hier_config.platforms.models.NACHostMode.MULTI_AUTH` | ثابت |
| `هير_إعداد_بلاتفورمس_موديلس_NAC_هوست_نمط_MULTI_HOST` | `hier_config.platforms.models.NACHostMode.MULTI_HOST` | ثابت |
| `هير_إعداد_بلاتفورمس_موديلس_NAC_هوست_نمط_MULTI_دومين` | `hier_config.platforms.models.NACHostMode.MULTI_DOMAIN` | ثابت |
| `هير_إعداد_بلاتفورمس_موديلس_NAC_هوست_نمط_سينجل_HOST` | `hier_config.platforms.models.NACHostMode.SINGLE_HOST` | ثابت |
| `هير_إعداد_بلاتفورمس_موديلس_ينتيرفاك_دوبليكس_AUTO` | `hier_config.platforms.models.InterfaceDuplex.AUTO` | ثابت |
| `هير_إعداد_بلاتفورمس_موديلس_ينتيرفاك_دوبليكس_FULL` | `hier_config.platforms.models.InterfaceDuplex.FULL` | ثابت |
| `هير_إعداد_بلاتفورمس_موديلس_ينتيرفاك_دوبليكس_HALF` | `hier_config.platforms.models.InterfaceDuplex.HALF` | ثابت |
| `هير_إعداد_بلاتفورمس_موديلس_ينتيرفاك_دوت_1_ق_نمط_اكسيس` | `hier_config.platforms.models.InterfaceDot1qMode.ACCESS` | ثابت |
| `هير_إعداد_بلاتفورمس_موديلس_ينتيرفاك_دوت_1_ق_نمط_تاجيد` | `hier_config.platforms.models.InterfaceDot1qMode.TAGGED` | ثابت |
| `هير_إعداد_بلاتفورمس_موديلس_ينتيرفاك_دوت_1_ق_نمط_تاجيد_ALL` | `hier_config.platforms.models.InterfaceDot1qMode.TAGGED_ALL` | ثابت |
| `هير_إعداد_بلوجينس_TYPE_تشيكينج` | `hier_config.plugins.TYPE_CHECKING` | ثابت |
| `هير_إعداد_تري_الجوريثمس_TYPE_تشيكينج` | `hier_config.tree_algorithms.TYPE_CHECKING` | ثابت |
| `هير_إعداد_فورماتس_TYPE_تشيكينج` | `hier_config.formats.TYPE_CHECKING` | ثابت |
| `هير_إعداد_فورماتس_نيتكونف_BASE_NS` | `hier_config.formats.NETCONF_BASE_NS` | ثابت |
| `هير_إعداد_موديلس_بلاتفورم_ARUBA_AOSCX` | `hier_config.models.Platform.ARUBA_AOSCX` | ثابت |
| `هير_إعداد_موديلس_بلاتفورم_CISCO_IOS` | `hier_config.models.Platform.CISCO_IOS` | ثابت |
| `هير_إعداد_موديلس_بلاتفورم_CISCO_NXOS` | `hier_config.models.Platform.CISCO_NXOS` | ثابت |
| `هير_إعداد_موديلس_بلاتفورم_CISCO_XR` | `hier_config.models.Platform.CISCO_XR` | ثابت |
| `هير_إعداد_موديلس_بلاتفورم_HP_بروكورف` | `hier_config.models.Platform.HP_PROCURVE` | ثابت |
| `هير_إعداد_موديلس_بلاتفورم_HP_كومواري5` | `hier_config.models.Platform.HP_COMWARE5` | ثابت |
| `هير_إعداد_موديلس_بلاتفورم_NOKIA_SRL` | `hier_config.models.Platform.NOKIA_SRL` | ثابت |
| `هير_إعداد_موديلس_بلاتفورم_VYOS` | `hier_config.models.Platform.VYOS` | ثابت |
| `هير_إعداد_موديلس_بلاتفورم_اريستا_EOS` | `hier_config.models.Platform.ARISTA_EOS` | ثابت |
| `هير_إعداد_موديلس_بلاتفورم_جونيبير_JUNOS` | `hier_config.models.Platform.JUNIPER_JUNOS` | ثابت |
| `هير_إعداد_موديلس_بلاتفورم_جينيريك` | `hier_config.models.Platform.GENERIC` | ثابت |
| `هير_إعداد_موديلس_بلاتفورم_روكوس_فاستيرون` | `hier_config.models.Platform.RUCKUS_FASTIRON` | ثابت |
| `هير_إعداد_موديلس_بلاتفورم_فورتينيت_فورتيوس` | `hier_config.models.Platform.FORTINET_FORTIOS` | ثابت |
| `هير_إعداد_موديلس_بلاتفورم_هواوي_VRP` | `hier_config.models.Platform.HUAWEI_VRP` | ثابت |
| `هير_إعداد_موديلس_نيجاتيون_ستراتيجي_REGEX_SUB` | `hier_config.models.NegationStrategy.REGEX_SUB` | ثابت |
| `هير_إعداد_موديلس_نيجاتيون_ستراتيجي_افتراضي` | `hier_config.models.NegationStrategy.DEFAULT` | ثابت |
| `هير_إعداد_موديلس_نيجاتيون_ستراتيجي_ريبلاك` | `hier_config.models.NegationStrategy.REPLACE` | ثابت |
