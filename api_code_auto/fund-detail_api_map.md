# 基金管理（基金详情接口清单）

## 说明
- 仅统计 dueDiligence/index.vue 中未注释、且路径位于 src/views/fundPlat 的组件。
- 一级模块固定归到基金管理；二级模块使用页面 Title/value-title，接口名仍取后端 @ApiOperation(value)。
- 默认只统计对应组件文件里直接 import 的 src/api 接口，支持 @/api 和解析到 src/api 的相对路径导入，不递归其子组件。

## 入口文件
- `src/views/fundPlat/dueDiligence/index.vue`

## 模块接口

### 基本信息
- 组件文件：`src/views/fundPlat/mujijin/component/View.vue`, `src/views/fundPlat/mujijin/component/Modify.vue`, `src/views/fundPlat/mujijin/component/addFund/Select.vue`, `src/api/ei-web/common.js`, `src/api/ei-web/fundDetail.js`, `src/api/ei-web/projPart.js`, `src/api/mujijin/index.js`, `src/api/project/index.js`, `src/api/zijijin/index.js`
- `POST /fundInfo/add` | 接口名：`新增基金信息` | 函数：`fundInfoSave` | API文件：`src/api/mujijin/index.js:71` | 来源组件：`src/views/fundPlat/mujijin/component/View.vue`、`src/views/fundPlat/mujijin/component/Modify.vue`、`src/api/mujijin/index.js`
- `GET /fundInfo/detail` | 接口名：`获取基金信息详情` | 函数：`fundInfoDetail` | API文件：`src/api/mujijin/index.js:87` | 来源组件：`src/views/fundPlat/mujijin/component/View.vue`、`src/views/fundPlat/mujijin/component/Modify.vue`、`src/api/mujijin/index.js`
- `POST /fundMcInfoList` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/ei-web/McInfo.js:20` | 来源组件：`src/views/fundPlat/mujijin/component/View.vue`、`src/views/fundPlat/mujijin/component/Modify.vue`
- `POST /BPI/FUND/saveEntBaseInfo` | 接口名：`保存企业详细信息` | 函数：`saveEntBaseInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:339` | 来源组件：`src/views/fundPlat/mujijin/component/View.vue`、`src/views/fundPlat/mujijin/component/Modify.vue`
- `POST /fundInfo/list` | 接口名：`基金信息列表` | 函数：`fundInfoList` | API文件：`src/api/mujijin/index.js:12` | 来源组件：`src/views/fundPlat/mujijin/component/Modify.vue`、`src/api/mujijin/index.js`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`projfunderList` | API文件：`src/api/mujijin/index.js:63` | 来源组件：`src/views/fundPlat/mujijin/component/Modify.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `GET /entBaseInfo/entInfoByEntId/{param}` | 接口名：`获取企业基本信息` | 函数：`entInfoByEntId` | API文件：`src/api/ei-web/fundDetail.js:300` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /fundInfo/cashRegister/{param}` | 接口名：`获取基金现金流登记详细信息` | 函数：`fundInfocashRegister` | API文件：`src/api/ei-web/projPart.js:145` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /fundInfo/saveCashRegister` | 接口名：`基金现金流登记保存` | 函数：`fundInfosaveCashRegister` | API文件：`src/api/ei-web/projPart.js:1763` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /fundInfo/allFundList` | 接口名：`基金信息列表` | 函数：`allFundList` | API文件：`src/api/mujijin/index.js:21` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/cashRegisterList` | 接口名：`基金现金流登记列表` | 函数：`fundInfocashRegisterList` | API文件：`src/api/mujijin/index.js:28` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/addSubFund` | 接口名：`修改专项子基金` | 函数：`addSubFund` | API文件：`src/api/mujijin/index.js:79` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/updateStatus` | 接口名：`更新基金状态` | 函数：`fundInfoupdateStatus` | API文件：`src/api/mujijin/index.js:102` | 来源组件：`src/api/mujijin/index.js`
- `GET /fundInfo/getHeadInfo/{param}` | 接口名：`获取基金头部信息` | 函数：`fundHeadInfo` | API文件：`src/api/mujijin/index.js:303` | 来源组件：`src/api/mujijin/index.js`
- `DELETE /fundInfo/deleteInfo/{param}` | 接口名：`删除基金` | 函数：`fundDelete` | API文件：`src/api/project/index.js:262` | 来源组件：`src/api/project/index.js`
- `POST /fundInfo/subList` | 接口名：`子基金列表` | 函数：`fundInfoSubList` | API文件：`src/api/zijijin/index.js:11` | 来源组件：`src/api/zijijin/index.js`
- `GET /fundInfo/subDetail` | 接口名：`获取基金信息详情` | 函数：`childFundDetail` | API文件：`src/api/zijijin/index.js:37` | 来源组件：`src/api/zijijin/index.js`

### 关键人士锁定
- 组件文件：`src/api/jincai/apiServer.js`
- `POST /lock/saveLockInfo` | 接口名：`保存基金幕资明细信息` | 函数：`saveLockInfo` | API文件：`src/api/jincai/apiServer.js:1221` | 来源组件：`src/api/jincai/apiServer.js`
- `GET /lock/getLockList` | 接口名：`关键人事锁定` | 函数：`getLockList` | API文件：`src/api/jincai/apiServer.js:1229` | 来源组件：`src/api/jincai/apiServer.js`
- `GET /lock/lockInfoDetail` | 接口名：`详情` | 函数：`lockInfoDetail` | API文件：`src/api/jincai/apiServer.js:1237` | 来源组件：`src/api/jincai/apiServer.js`

### 申请材料
- 组件文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundFileFilingController.java`
- `POST /fundFileFiling/list` | 接口名：`基金附件备案表列表` | 函数：`list` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundFileFilingController.java:79` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundFileFilingController.java`
- `POST /fundFileFiling/save` | 接口名：`保存基金附件备案表` | 函数：`save` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundFileFilingController.java:105` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundFileFilingController.java`
- `GET /fundFileFiling/{id}` | 接口名：`获取基金附件备案表详情` | 函数：`detail` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundFileFilingController.java:163` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundFileFilingController.java`
- `DELETE /fundFileFiling/delete` | 接口名：`删除基金附件备案表` | 函数：`delete` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundFileFilingController.java:192` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundFileFilingController.java`

### 账户信息
- 组件文件：`src/views/fundPlat/AccountInfo/index.vue`, `src/views/fundPlat/AccountInfo/components/tableList.vue`, `src/views/fundPlat/AccountInfo/components/dialog.vue`, `src/views/fundPlat/AccountInfo/components/formPage.vue`
- `POST /bank/list` | 接口名：`银行信息表列表` | 函数：`bankList` | API文件：`src/api/ei-web/accountInfo.js:3` | 来源组件：`src/views/fundPlat/AccountInfo/components/tableList.vue`
- `DELETE /bank/delete/{param}` | 接口名：`删除银行信息表` | 函数：`bankDel` | API文件：`src/api/ei-web/accountInfo.js:17` | 来源组件：`src/views/fundPlat/AccountInfo/components/tableList.vue`
- `GET /bank/detail/{param}` | 接口名：`获取银行信息表详情` | 函数：`bankDetail` | API文件：`src/api/ei-web/accountInfo.js:24` | 来源组件：`src/views/fundPlat/AccountInfo/components/dialog.vue`
- `POST /bank/add` | 接口名：`新增银行信息表` | 函数：`bankAdd` | API文件：`src/api/ei-web/accountInfo.js:31` | 来源组件：`src/views/fundPlat/AccountInfo/components/dialog.vue`

### 管理人信息
- 组件文件：`src/views/fundPlat/mujijin/component/View.vue`, `src/views/fundPlat/mujijin/component/Modify.vue`, `src/views/fundPlat/mujijin/component/addFund/Select.vue`, `src/api/ei-web/McInfo.js`, `src/api/ei-web/fundDetail.js`, `src/api/ei-web/projPart.js`, `src/api/jincai/apiServer.js`
- `POST /fundMcInfo/add` | 接口名：`基金管理人新增` | 函数：`fundMcInfoAdd` | API文件：`src/api/ei-web/McInfo.js:4` | 来源组件：`src/api/ei-web/McInfo.js`
- `POST /fundMc/check` | 接口名：`检查管理人人是否存在` | 函数：`fundMcCheck` | API文件：`src/api/ei-web/McInfo.js:11` | 来源组件：`src/api/ei-web/McInfo.js`
- `POST /fundMcInfoList` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/ei-web/McInfo.js:20` | 来源组件：`src/api/ei-web/McInfo.js`
- `POST /fundMcInfo/update` | 接口名：`基金管理人编辑` | 函数：`fundMcInfoUpdate` | API文件：`src/api/ei-web/McInfo.js:43` | 来源组件：`src/api/ei-web/McInfo.js`
- `GET /fundMcInfo/detail` | 接口名：`基金管理人详情` | 函数：`fundMcInfoDetail` | API文件：`src/api/ei-web/McInfo.js:52` | 来源组件：`src/api/ei-web/McInfo.js`
- `POST /manageTeam/list` | 接口名：`列表` | 函数：`manageList` | API文件：`src/api/ei-web/fundDetail.js:368` | 来源组件：`src/api/ei-web/fundDetail.js`
- `POST /manageTeam/add` | 接口名：`新增` | 函数：`manageAdd` | API文件：`src/api/ei-web/fundDetail.js:376` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /manageTeam/detail/{param}` | 接口名：`获取详情` | 函数：`manageDetail` | API文件：`src/api/ei-web/fundDetail.js:384` | 来源组件：`src/api/ei-web/fundDetail.js`
- `DELETE /manageTeam/delete/{param}` | 接口名：`删除` | 函数：`manageDelete` | API文件：`src/api/ei-web/fundDetail.js:391` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /fundMc/projObjectList` | 接口名：`企业获取项目列表` | 函数：`projObjectList` | API文件：`src/api/ei-web/projPart.js:1069` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /fundMcInfoList` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/jincai/apiServer.js:213` | 来源组件：`src/api/jincai/apiServer.js`

### 投资人信息
- 组件文件：`src/views/fundPlat/InvestorInformation/index.vue`, `src/views/fundPlat/InvestorInformation/components/update.vue`, `src/views/fundPlat/InvestorInformation/components/updatedetail.vue`, `src/api/ei-web/surveyPlan.js`
- `POST /inveDetail/list` | 接口名：`列表` | 函数：`inveDetaillist` | API文件：`src/api/zijijin/index.js:242` | 来源组件：`src/views/fundPlat/InvestorInformation/index.vue`
- `DELETE /inveDetail/delete/{param}` | 接口名：`删除` | 函数：`inveDetaildelete` | API文件：`src/api/zijijin/index.js:426` | 来源组件：`src/views/fundPlat/InvestorInformation/index.vue`
- `GET /inveDetail/totalDetail/{param}` | 接口名：`列表合计` | 函数：`totalDetail` | API文件：`src/api/zijijin/index.js:775` | 来源组件：`src/views/fundPlat/InvestorInformation/index.vue`
- `GET /inveInfo/inveInfoList` | 接口名：`出资人信息列表` | 函数：`inveInfoList` | API文件：`src/api/ei-web/inveManage.js:4` | 来源组件：`src/views/fundPlat/InvestorInformation/index.vue`、`src/views/fundPlat/InvestorInformation/components/update.vue`、`src/views/fundPlat/InvestorInformation/components/updatedetail.vue`
- `POST /inveDetail/add` | 接口名：`新增` | 函数：`inveDetailadd` | API文件：`src/api/ei-web/projPart.js:1260` | 来源组件：`src/views/fundPlat/InvestorInformation/index.vue`、`src/views/fundPlat/InvestorInformation/components/update.vue`、`src/views/fundPlat/InvestorInformation/components/updatedetail.vue`
- `UNKNOWN /inveDetail/detail/{param}` | 接口名：`获取详情` | 函数：`inveDetaildetail` | API文件：`src/api/ei-web/projPart.js:1714` | 来源组件：`src/views/fundPlat/InvestorInformation/components/update.vue`、`src/views/fundPlat/InvestorInformation/components/updatedetail.vue`
- `POST /surveyPlan/list` | 接口名：`项目尽调列表` | 函数：`list` | API文件：`src/api/ei-web/surveyPlan.js:3` | 来源组件：`src/api/ei-web/surveyPlan.js`
- `GET /surveyPlan/detail/{param}` | 接口名：`获取项目尽调详情` | 函数：`detail` | API文件：`src/api/ei-web/surveyPlan.js:11` | 来源组件：`src/api/ei-web/surveyPlan.js`
- `POST /surveyPlan/add` | 接口名：`项目尽调新增` | 函数：`add` | API文件：`src/api/ei-web/surveyPlan.js:18` | 来源组件：`src/api/ei-web/surveyPlan.js`
- `DELETE /surveyPlan/delete/{param}` | 接口名：`项目尽调删除` | 函数：`del` | API文件：`src/api/ei-web/surveyPlan.js:26` | 来源组件：`src/api/ei-web/surveyPlan.js`

### 基金走访
- 组件文件：`src/views/fundPlat/fundVisit/index.vue`, `src/views/fundPlat/fundVisit/components/update.vue`, `src/api/ei-web/common.js`, `src/api/ei-web/projPart.js`
- `POST /track/list` | 接口名：`基金走访` | 函数：`trackList` | API文件：`src/api/mujijin/index.js:324` | 来源组件：`src/views/fundPlat/fundVisit/index.vue`
- `DELETE /track/delete` | 接口名：`删除基金走访/项目跟踪接口` | 函数：`trackDel` | API文件：`src/api/mujijin/index.js:368` | 来源组件：`src/views/fundPlat/fundVisit/index.vue`
- `POST /track/add` | 接口名：`新增基金走访/项目跟踪、资源池走访` | 函数：`trackAdd` | API文件：`src/api/mujijin/index.js:341` | 来源组件：`src/views/fundPlat/fundVisit/components/update.vue`
- `POST /track/update` | 接口名：`修改基金走访/项目跟踪接口` | 函数：`trackUpdate` | API文件：`src/api/mujijin/index.js:350` | 来源组件：`src/views/fundPlat/fundVisit/components/update.vue`
- `GET /track/detail` | 接口名：`获取基金走访/项目跟踪接口详情` | 函数：`trackDetail` | API文件：`src/api/mujijin/index.js:359` | 来源组件：`src/views/fundPlat/fundVisit/components/update.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `GET /surveyPlan/member/{param}` | 接口名：`项目尽调列表` | 函数：`surveyPlanmember` | API文件：`src/api/ei-web/projPart.js:1133` | 来源组件：`src/api/ei-web/projPart.js`

### 基金立项
- 组件文件：`src/views/fundPlat/fundestablishment/index.vue`, `src/views/fundPlat/fundestablishment/components/update.vue`, `src/views/fundPlat/fundestablishment/components/updatedetail.vue`
- `POST /meetingDetail/fundAppList` | 接口名：`基金立项列表` | 函数：`meetingDetailfundAppList` | API文件：`src/api/zijijin/index.js:150` | 来源组件：`src/views/fundPlat/fundestablishment/index.vue`
- `GET /meetingDetail/fundMeetingDelete` | 接口名：`基金议案详情` | 函数：`meetingDetailfundMeetingDelete` | API文件：`src/api/zijijin/index.js:384` | 来源组件：`src/views/fundPlat/fundestablishment/index.vue`
- `GET /meetingDetail/fundMeetingDetail` | 接口名：`基金立项详情/预审会、投决会` | 函数：`meetingDetailfundMeetingDetail` | API文件：`src/api/ei-web/projPart.js:105` | 来源组件：`src/views/fundPlat/fundestablishment/index.vue`、`src/views/fundPlat/fundestablishment/components/update.vue`、`src/views/fundPlat/fundestablishment/components/updatedetail.vue`
- `GET /result/detailInfo` | 接口名：`获取会议管理-会议结果-会议结果录入详情` | 函数：`resultDetail` | API文件：`src/api/ei-web/projPart.js:244` | 来源组件：`src/views/fundPlat/fundestablishment/index.vue`
- `POST /meetingDetail/addFundApp` | 接口名：`新增基金立项` | 函数：`meetingDetailaddFundApp` | API文件：`src/api/ei-web/projPart.js:1188` | 来源组件：`src/views/fundPlat/fundestablishment/components/update.vue`、`src/views/fundPlat/fundestablishment/components/updatedetail.vue`
- `GET /meetingDetail/generateName` | 接口名：`会议案名称获取接口` | 函数：`meetingDetailgenerateName` | API文件：`src/api/ei-web/projPart.js:58` | 来源组件：`src/views/fundPlat/fundestablishment/components/updatedetail.vue`
- `POST /backUp/saveBaseInfo` | 接口名：`基本信息保存接口` | 函数：`backUpsaveBaseInfo` | API文件：`src/api/ei-web/projPart.js:78` | 来源组件：`src/views/fundPlat/fundestablishment/components/updatedetail.vue`
- `GET /backUp/getBaseInfo` | 接口名：`返回基本信息` | 函数：`backUpgetBaseInfo` | API文件：`src/api/ei-web/projPart.js:93` | 来源组件：`src/views/fundPlat/fundestablishment/components/updatedetail.vue`

### 基金尽调
- 组件文件：`src/views/fundPlat/fundInvestigate/index.vue`, `src/views/fundPlat/fundInvestigate/form.vue`
- `POST /surveyPlan/list` | 接口名：`项目尽调列表` | 函数：`list` | API文件：`src/api/ei-web/surveyPlan.js:3` | 来源组件：`src/views/fundPlat/fundInvestigate/index.vue`
- `POST /surveyPlan/add` | 接口名：`项目尽调新增` | 函数：`add` | API文件：`src/api/ei-web/surveyPlan.js:18` | 来源组件：`src/views/fundPlat/fundInvestigate/index.vue`
- `DELETE /surveyPlan/delete/{param}` | 接口名：`项目尽调删除` | 函数：`del` | API文件：`src/api/ei-web/surveyPlan.js:26` | 来源组件：`src/views/fundPlat/fundInvestigate/index.vue`
- `GET /surveyPlan/detail/{param}` | 接口名：`获取项目尽调详情` | 函数：`detail` | API文件：`src/api/ei-web/surveyPlan.js:11` | 来源组件：`src/views/fundPlat/fundInvestigate/form.vue`

### 所属企业预审会
- 组件文件：`src/views/fundPlat/fundInveMeeting/index.vue`, `src/views/fundPlat/fundInveMeeting/components/update.vue`, `src/views/fundPlat/fundInveMeeting/components/updatedetail.vue`, `src/views/fundPlat/fundInveMeeting/components/feedback.vue`, `src/api/ei-web/fundDetail.js`, `src/api/ei-web/projPart.js`
- `POST /meetingDetail/addFundInvestmentMeeting` | 接口名：`基金投委会` | 函数：`addFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:65` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /meetingDetail/pageFundInvestmentMeeting` | 接口名：`基金投委会分页` | 函数：`pageFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:73` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /meetingDetail/detailFundInvestmentMeeting` | 接口名：`基金投委会详情` | 函数：`detailFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:81` | 来源组件：`src/api/ei-web/fundDetail.js`
- `DELETE /meetingDetail/deleteFundInvestmentMeeting` | 接口名：`删除基金投委会` | 函数：`deleteFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:89` | 来源组件：`src/api/ei-web/fundDetail.js`
- `POST /meetingDetail/addPartyMeeting` | 接口名：`保存党委会` | 函数：`addCpMeeting` | API文件：`src/api/ei-web/projPart.js:1037` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /meetingDetail/partyMeetingPage` | 接口名：`党委会分页` | 函数：`partyMeetinglist` | API文件：`src/api/ei-web/projPart.js:1061` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /meetingDetail/detailPartyMeetResolution` | 接口名：`党委会详情` | 函数：`detailPartyMeetResolution` | API文件：`src/api/ei-web/projPart.js:1084` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/addPreMeeting` | 接口名：`保存预审会` | 函数：`meetingDetailaddPreMeeting` | API文件：`src/api/ei-web/projPart.js:1112` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/preMeetinglist` | 接口名：`预审会列表` | 函数：`meetingDetailpreMeetinglist` | API文件：`src/api/ei-web/projPart.js:1399` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /meetingDetail/deletePreMeeting/{param}` | 接口名：`删除预审会议` | 函数：`meetingDetaildeletePreMeeting` | API文件：`src/api/ei-web/projPart.js:1406` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/fundInveMeeting/index.vue`
- `GET /meetingDetail/fundMeetingDelete` | 接口名：`基金议案详情` | 函数：`meetingDetailfundMeetingDelete` | API文件：`src/api/zijijin/index.js:384` | 来源组件：`src/views/fundPlat/fundInveMeeting/index.vue`
- `GET /backUp/getBaseInfo` | 接口名：`返回基本信息` | 函数：`backUpgetBaseInfo` | API文件：`src/api/ei-web/projPart.js:93` | 来源组件：`src/views/fundPlat/fundInveMeeting/index.vue`、`src/views/fundPlat/fundInveMeeting/components/update.vue`、`src/views/fundPlat/fundInveMeeting/components/updatedetail.vue`、`src/views/fundPlat/fundInveMeeting/components/feedback.vue`
- `GET /meetingDetail/fundMeetingDetail` | 接口名：`基金立项详情/预审会、投决会` | 函数：`meetingDetailfundMeetingDetail` | API文件：`src/api/ei-web/projPart.js:105` | 来源组件：`src/views/fundPlat/fundInveMeeting/index.vue`、`src/views/fundPlat/fundInveMeeting/components/update.vue`、`src/views/fundPlat/fundInveMeeting/components/updatedetail.vue`
- `GET /result/detailInfo` | 接口名：`获取会议管理-会议结果-会议结果录入详情` | 函数：`resultDetail` | API文件：`src/api/ei-web/projPart.js:244` | 来源组件：`src/views/fundPlat/fundInveMeeting/index.vue`
- `POST /inveDetail/list` | 接口名：`列表` | 函数：`inveDetaillist` | API文件：`src/api/zijijin/index.js:242` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/update.vue`、`src/views/fundPlat/fundInveMeeting/components/updatedetail.vue`
- `POST /backUp/saveBaseInfo` | 接口名：`基本信息保存接口` | 函数：`backUpsaveBaseInfo` | API文件：`src/api/ei-web/projPart.js:78` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/update.vue`
- `GET /meetingDetail/initMeetingDetail` | 接口名：`基金预审会的最新审核的数据` | 函数：`initMeetingDetail` | API文件：`src/api/ei-web/projPart.js:117` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/update.vue`
- `GET /meetingDetail/getDeptManager` | 接口名：`获取当前登录人的部门总监` | 函数：`meetingDetailgetDeptManager` | API文件：`src/api/ei-web/projPart.js:1146` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/update.vue`
- `POST /meetingDetail/addFundMeeting` | 接口名：`基金保存预审会` | 函数：`meetingDetailaddFundMeeting` | API文件：`src/api/ei-web/projPart.js:1153` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/update.vue`
- `GET /fundInfo/detail` | 接口名：`获取基金信息详情` | 函数：`fundInfoDetail` | API文件：`src/api/mujijin/index.js:87` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/updatedetail.vue`
- `GET /meetingDetail/generateName` | 接口名：`会议案名称获取接口` | 函数：`meetingDetailgenerateName` | API文件：`src/api/ei-web/projPart.js:58` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/updatedetail.vue`
- `GET /investMeeting/detail` | 接口名：`会议管理获取详情` | 函数：`investMeetingdetail` | API文件：`src/api/ei-web/projPart.js:192` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/updatedetail.vue`、`src/views/fundPlat/fundInveMeeting/components/feedback.vue`
- `GET /meetingDetail/riskDeatil` | 接口名：`获取议案价值与风险判断表详情` | 函数：`meetingDetailriskDeatil` | API文件：`src/api/ei-web/projPart.js:157` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/feedback.vue`
- `GET /meetingDetail/financeDeatil` | 接口名：`获取财务信息` | 函数：`meetingDetailfinanceDeatil` | API文件：`src/api/ei-web/projPart.js:169` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/feedback.vue`
- `GET /meetingDetail/termsDeatil` | 接口名：`获取拟定主要条款信息` | 函数：`meetingDetailtermsDeatil` | API文件：`src/api/ei-web/projPart.js:175` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/feedback.vue`
- `POST /meetingDetail/resultFeedBack` | 接口名：`基金投资决策结果反馈` | 函数：`meetingDetailresultFeedBack` | API文件：`src/api/ei-web/projPart.js:237` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/feedback.vue`

### 专家评审
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`, `D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundExpertReviewController.java`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /fundExpertReview/list` | 接口名：`基金专家评审信息列表` | 函数：`list` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundExpertReviewController.java:90` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundExpertReviewController.java`
- `POST /fundExpertReview/save` | 接口名：`新增基金专家评审信息` | 函数：`add` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundExpertReviewController.java:117` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundExpertReviewController.java`
- `GET /fundExpertReview/{id}` | 接口名：`获取基金专家评审信息详情` | 函数：`detail` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundExpertReviewController.java:170` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundExpertReviewController.java`
- `DELETE /fundExpertReview/delete` | 接口名：`删除基金专家评审信息` | 函数：`delete` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundExpertReviewController.java:228` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundExpertReviewController.java`

### 社会公示
- 组件文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundSocialPublicityController.java`
- `POST /fundSocialPublicity/list` | 接口名：`基金社会公示信息列表` | 函数：`list` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundSocialPublicityController.java:66` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundSocialPublicityController.java`
- `POST /fundSocialPublicity/save` | 接口名：`新增基金社会公示信息` | 函数：`save` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundSocialPublicityController.java:90` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundSocialPublicityController.java`
- `GET /fundSocialPublicity/{id}` | 接口名：`获取基金社会公示信息详情` | 函数：`detail` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundSocialPublicityController.java:121` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundSocialPublicityController.java`
- `DELETE /fundSocialPublicity/delete` | 接口名：`删除基金社会公示信息` | 函数：`delete` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundSocialPublicityController.java:134` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundSocialPublicityController.java`

### 所属企业投决会
- 组件文件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`, `src/views/fundPlat/fundInveVoteCommittee/components/update.vue`, `src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`, `src/views/fundPlat/fundInveVoteCommittee/components/feedback.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`
- `GET /meetingDetail/fundMeetingDelete` | 接口名：`基金议案详情` | 函数：`meetingDetailfundMeetingDelete` | API文件：`src/api/zijijin/index.js:384` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`
- `GET /backUp/getBaseInfo` | 接口名：`返回基本信息` | 函数：`backUpgetBaseInfo` | API文件：`src/api/ei-web/projPart.js:93` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `GET /meetingDetail/fundMeetingDetail` | 接口名：`基金立项详情/预审会、投决会` | 函数：`meetingDetailfundMeetingDetail` | API文件：`src/api/ei-web/projPart.js:105` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `GET /investMeeting/detail` | 接口名：`会议管理获取详情` | 函数：`investMeetingdetail` | API文件：`src/api/ei-web/projPart.js:192` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `POST /inveDetail/list` | 接口名：`列表` | 函数：`inveDetaillist` | API文件：`src/api/zijijin/index.js:242` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `GET /meetingDetail/initMeetingDetail` | 接口名：`基金预审会的最新审核的数据` | 函数：`initMeetingDetail` | API文件：`src/api/ei-web/projPart.js:117` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`
- `GET /meetingDetail/getDeptManager` | 接口名：`获取当前登录人的部门总监` | 函数：`meetingDetailgetDeptManager` | API文件：`src/api/ei-web/projPart.js:1146` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`
- `POST /meetingDetail/addFundDecisionMeeting` | 接口名：`基金保存投决会` | 函数：`addFundDecisionMeeting` | API文件：`src/api/ei-web/projPart.js:1174` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`
- `GET /fundInfo/detail` | 接口名：`获取基金信息详情` | 函数：`fundInfoDetail` | API文件：`src/api/mujijin/index.js:87` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `GET /meetingDetail/generateName` | 接口名：`会议案名称获取接口` | 函数：`meetingDetailgenerateName` | API文件：`src/api/ei-web/projPart.js:58` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `POST /meetingDetail/resultFeedBack` | 接口名：`基金投资决策结果反馈` | 函数：`meetingDetailresultFeedBack` | API文件：`src/api/ei-web/projPart.js:237` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/feedback.vue`
- `GET /result/detailInfo` | 接口名：`获取会议管理-会议结果-会议结果录入详情` | 函数：`resultDetail` | API文件：`src/api/ei-web/projPart.js:244` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/feedback.vue`

### 所属企业党组织会
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`

### 所属企业总经办会
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`

### 所属企业董事会
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`

### 资本投审会
- 组件文件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`, `src/views/fundPlat/fundInveVoteCommittee/components/update.vue`, `src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`, `src/views/fundPlat/fundInveVoteCommittee/components/feedback.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`
- `GET /meetingDetail/fundMeetingDelete` | 接口名：`基金议案详情` | 函数：`meetingDetailfundMeetingDelete` | API文件：`src/api/zijijin/index.js:384` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`
- `GET /backUp/getBaseInfo` | 接口名：`返回基本信息` | 函数：`backUpgetBaseInfo` | API文件：`src/api/ei-web/projPart.js:93` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `GET /meetingDetail/fundMeetingDetail` | 接口名：`基金立项详情/预审会、投决会` | 函数：`meetingDetailfundMeetingDetail` | API文件：`src/api/ei-web/projPart.js:105` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `GET /investMeeting/detail` | 接口名：`会议管理获取详情` | 函数：`investMeetingdetail` | API文件：`src/api/ei-web/projPart.js:192` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `POST /inveDetail/list` | 接口名：`列表` | 函数：`inveDetaillist` | API文件：`src/api/zijijin/index.js:242` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `GET /meetingDetail/initMeetingDetail` | 接口名：`基金预审会的最新审核的数据` | 函数：`initMeetingDetail` | API文件：`src/api/ei-web/projPart.js:117` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`
- `GET /meetingDetail/getDeptManager` | 接口名：`获取当前登录人的部门总监` | 函数：`meetingDetailgetDeptManager` | API文件：`src/api/ei-web/projPart.js:1146` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`
- `POST /meetingDetail/addFundDecisionMeeting` | 接口名：`基金保存投决会` | 函数：`addFundDecisionMeeting` | API文件：`src/api/ei-web/projPart.js:1174` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`
- `GET /fundInfo/detail` | 接口名：`获取基金信息详情` | 函数：`fundInfoDetail` | API文件：`src/api/mujijin/index.js:87` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `GET /meetingDetail/generateName` | 接口名：`会议案名称获取接口` | 函数：`meetingDetailgenerateName` | API文件：`src/api/ei-web/projPart.js:58` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `POST /meetingDetail/resultFeedBack` | 接口名：`基金投资决策结果反馈` | 函数：`meetingDetailresultFeedBack` | API文件：`src/api/ei-web/projPart.js:237` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/feedback.vue`
- `GET /result/detailInfo` | 接口名：`获取会议管理-会议结果-会议结果录入详情` | 函数：`resultDetail` | API文件：`src/api/ei-web/projPart.js:244` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/feedback.vue`

### 资本党委会
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`

### 资本总经办会
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`

### 资本董事会
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`, `src/api/ei-web/fundDetail.js`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /performance/list` | 接口名：`基金业绩列表` | 函数：`performanceList` | API文件：`src/api/ei-web/fundDetail.js:323` | 来源组件：`src/api/ei-web/fundDetail.js`
- `POST /performance/add` | 接口名：`新增基金业绩` | 函数：`performanceAdd` | API文件：`src/api/ei-web/fundDetail.js:331` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /performance/detail/{param}` | 接口名：`获取基金业绩详情` | 函数：`performanceDetail` | API文件：`src/api/ei-web/fundDetail.js:339` | 来源组件：`src/api/ei-web/fundDetail.js`
- `DELETE /performance/delete/{param}` | 接口名：`删除基金业绩` | 函数：`performanceDelete` | API文件：`src/api/ei-web/fundDetail.js:346` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /performance/init` | 接口名：`获取基金业绩回收金额和投资金额` | 函数：`performanceInit` | API文件：`src/api/ei-web/fundDetail.js:353` | 来源组件：`src/api/ei-web/fundDetail.js`
- `POST /performance/chart` | 接口名：`基金业绩图表` | 函数：`performanceChart` | API文件：`src/api/ei-web/fundDetail.js:360` | 来源组件：`src/api/ei-web/fundDetail.js`

### 决策备案
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`, `src/views/fundPlat/fundAssetsRecord/index.vue`, `src/views/fundPlat/fundAssetsRecord/components/form.vue`, `src/api/ei-web/common.js`, `src/api/mujijin/index.js`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /assetsRecord/list` | 接口名：`列表市国资委备案` | 函数：`assetsRecordList` | API文件：`src/api/ei-web/businessView.js:736` | 来源组件：`src/views/fundPlat/fundAssetsRecord/index.vue`
- `DELETE /assetsRecord/delete/{param}` | 接口名：`删除` | 函数：`assetsRecordDelete` | API文件：`src/api/ei-web/businessView.js:759` | 来源组件：`src/views/fundPlat/fundAssetsRecord/index.vue`
- `GET /assetsRecord/detail/{param}` | 接口名：`获取详情` | 函数：`assetsRecordDetail` | API文件：`src/api/ei-web/businessView.js:744` | 来源组件：`src/views/fundPlat/fundAssetsRecord/components/form.vue`
- `POST /assetsRecord/save` | 接口名：`保存` | 函数：`assetsRecordSave` | API文件：`src/api/ei-web/businessView.js:751` | 来源组件：`src/views/fundPlat/fundAssetsRecord/components/form.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `POST /backfill/list` | 接口名：`返投认定填报信息列表` | 函数：`backfillList` | API文件：`src/api/mujijin/index.js:418` | 来源组件：`src/api/mujijin/index.js`
- `POST /backfill/add` | 接口名：`新增返投认定填报信息` | 函数：`backfillAdd` | API文件：`src/api/mujijin/index.js:425` | 来源组件：`src/api/mujijin/index.js`
- `DELETE /backfill/delete/{param}` | 接口名：`删除返投认定填报信息` | 函数：`backfillDel` | API文件：`src/api/mujijin/index.js:432` | 来源组件：`src/api/mujijin/index.js`
- `GET /backfill/detail/{param}` | 接口名：`获取返投认定填报信息详情` | 函数：`backfillDetail` | API文件：`src/api/mujijin/index.js:438` | 来源组件：`src/api/mujijin/index.js`

### 基金投决会
- 组件文件：`src/views/fundPlat/mujijin/component/View.vue`, `src/views/fundPlat/mujijin/component/Modify.vue`, `src/views/fundPlat/mujijin/component/addFund/Select.vue`, `src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`, `src/api/ei-web/fundDetail.js`, `src/api/mujijin/index.js`
- `POST /meetingDetail/addInveMeeting` | 接口名：`保存投委会` | 函数：`meetingDetailaddInveMeeting` | API文件：`src/api/ei-web/projPart.js:1281` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/inveMeetinglist` | 接口名：`投委会列表` | 函数：`meetingDetailinveMeetinglist` | API文件：`src/api/zijijin/index.js:249` | 来源组件：`src/api/zijijin/index.js`
- `GET /invcom/list` | 接口名：`基金投委会表列表` | 函数：`fundDetailInnerList` | API文件：`src/api/ei-web/fundDetail.js:12` | 来源组件：`src/api/ei-web/fundDetail.js`
- `DELETE /fundinvcom/delete/{param}` | 接口名：`删除内部机构` | 函数：`deleteFundIncom` | API文件：`src/api/ei-web/fundDetail.js:20` | 来源组件：`src/api/ei-web/fundDetail.js`
- `POST /invcom/add` | 接口名：`新增基金投委会表` | 函数：`invcomadd` | API文件：`src/api/ei-web/projPart.js:1267` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /invcom/updatePerson` | 接口名：`更新内部机构人员接口` | 函数：`invcomupdatePerson` | API文件：`src/api/ei-web/projPart.js:1274` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /invcom/getPerson/{param}` | 接口名：`投委会人员` | 函数：`invcomgetPerson` | API文件：`src/api/ei-web/projPart.js:1719` | 来源组件：`src/api/ei-web/projPart.js`
- `DELETE /fundinvcom/deletePerson/{param}` | 接口名：`删除基金投委会人员` | 函数：`fundinvcomdeletePerson` | API文件：`src/api/ei-web/projPart.js:1725` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /track/list` | 接口名：`基金走访` | 函数：`trackList` | API文件：`src/api/mujijin/index.js:324` | 来源组件：`src/api/mujijin/index.js`
- `POST /track/synergyProjList` | 接口名：`项目跟踪` | 函数：`trackProjList` | API文件：`src/api/mujijin/index.js:332` | 来源组件：`src/api/mujijin/index.js`
- `POST /track/add` | 接口名：`新增基金走访/项目跟踪、资源池走访` | 函数：`trackAdd` | API文件：`src/api/mujijin/index.js:341` | 来源组件：`src/api/mujijin/index.js`
- `POST /track/update` | 接口名：`修改基金走访/项目跟踪接口` | 函数：`trackUpdate` | API文件：`src/api/mujijin/index.js:350` | 来源组件：`src/api/mujijin/index.js`
- `GET /track/detail` | 接口名：`获取基金走访/项目跟踪接口详情` | 函数：`trackDetail` | API文件：`src/api/mujijin/index.js:359` | 来源组件：`src/api/mujijin/index.js`
- `DELETE /track/delete` | 接口名：`删除基金走访/项目跟踪接口` | 函数：`trackDel` | API文件：`src/api/mujijin/index.js:368` | 来源组件：`src/api/mujijin/index.js`

### 协议签订
- 组件文件：`src/views/fundPlat/mujijin/investmentAgreement/index.vue`, `src/views/fundPlat/mujijin/investmentAgreement/components/update.vue`, `src/views/fundPlat/mujijin/investmentAgreement/components/restockModal.vue`, `src/views/fundPlat/mujijin/investmentAgreement/components/hostoryList.vue`, `src/views/fundPlat/mujijin/investmentAgreement/components/updateCopy.vue`, `src/api/ei-web/common.js`
- `GET /contractFile/listAggree` | 接口名：`投资协议数据表列表` | 函数：`contractFilelistAggree` | API文件：`src/api/ei-web/projPart.js:823` | 来源组件：`src/views/fundPlat/mujijin/investmentAgreement/index.vue`、`src/views/fundPlat/mujijin/investmentAgreement/components/restockModal.vue`
- `DELETE /contractFile/deleteAggree/{param}` | 接口名：`删除投资协议数据表` | 函数：`contractFiledeleteAggree` | API文件：`src/api/ei-web/projPart.js:845` | 来源组件：`src/views/fundPlat/mujijin/investmentAgreement/index.vue`
- `GET /contractFile/detail/{param}` | 接口名：`获取项目合同文件信息详情` | 函数：`contractFiledetail` | API文件：`src/api/ei-web/projPart.js:858` | 来源组件：`src/views/fundPlat/mujijin/investmentAgreement/index.vue`、`src/views/fundPlat/mujijin/investmentAgreement/components/update.vue`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`getfundInfo` | API文件：`src/api/ei-web/resourcePool.js:43` | 来源组件：`src/views/fundPlat/mujijin/investmentAgreement/index.vue`
- `GET /contractFile/getCode` | 接口名：`获取协议编码` | 函数：`contractFilegetCode` | API文件：`src/api/ei-web/projPart.js:888` | 来源组件：`src/views/fundPlat/mujijin/investmentAgreement/components/update.vue`
- `POST /contractFile/addFundAggree` | 接口名：`基金新增投资协议` | 函数：`addFundAggree` | API文件：`src/api/ei-web/projPart.js:903` | 来源组件：`src/views/fundPlat/mujijin/investmentAgreement/components/update.vue`
- `POST /contractFile/addAggree` | 接口名：`新增投资协议` | 函数：`addAggree` | API文件：`src/api/ei-web/projPart.js:896` | 来源组件：`src/views/fundPlat/mujijin/investmentAgreement/components/updateCopy.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 基金出资
- 组件文件：`src/views/fundPlat/Contributions/index.vue`, `src/views/fundPlat/Contributions/components/update.vue`, `src/views/fundPlat/Contributions/components/updatedetail.vue`, `src/views/fundPlat/Contributions/components/Select.vue`
- `POST /payment/listFund` | 接口名：`基金投资支付列表` | 函数：`paymentlistFund` | API文件：`src/api/zijijin/index.js:183` | 来源组件：`src/views/fundPlat/Contributions/index.vue`
- `DELETE /payment/delete/{param}` | 接口名：`删除投资支付表（四合一）` | 函数：`paymentdelete` | API文件：`src/api/zijijin/index.js:390` | 来源组件：`src/views/fundPlat/Contributions/index.vue`
- `GET /payment/detailFund/{param}` | 接口名：`基金/项目投资支付详情` | 函数：`paymentdetailFund` | API文件：`src/api/ei-web/projPart.js:99` | 来源组件：`src/views/fundPlat/Contributions/index.vue`、`src/views/fundPlat/Contributions/components/update.vue`、`src/views/fundPlat/Contributions/components/updatedetail.vue`
- `GET /payment/contractInitDetail` | 接口名：`新增基金详情-出资初始化数据` | 函数：`contractInitDetail` | API文件：`src/api/ei-web/projPart.js:1209` | 来源组件：`src/views/fundPlat/Contributions/index.vue`、`src/views/fundPlat/Contributions/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/Contributions/index.vue`、`src/views/fundPlat/Contributions/components/update.vue`
- `POST /inveDetail/list` | 接口名：`列表` | 函数：`inveDetaillist` | API文件：`src/api/zijijin/index.js:242` | 来源组件：`src/views/fundPlat/Contributions/components/update.vue`、`src/views/fundPlat/Contributions/components/updatedetail.vue`
- `POST /payment/addFund` | 接口名：`投资支付新增` | 函数：`paymentaddFund` | API文件：`src/api/ei-web/projPart.js:1195` | 来源组件：`src/views/fundPlat/Contributions/components/update.vue`、`src/views/fundPlat/Contributions/components/updatedetail.vue`
- `POST /bank/list` | 接口名：`银行信息表列表` | 函数：`bankList` | API文件：`src/api/ei-web/accountInfo.js:3` | 来源组件：`src/views/fundPlat/Contributions/components/update.vue`、`src/views/fundPlat/Contributions/components/updatedetail.vue`
- `POST /fundMcInfoList` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/ei-web/McInfo.js:20` | 来源组件：`src/views/fundPlat/Contributions/components/update.vue`、`src/views/fundPlat/Contributions/components/updatedetail.vue`
- `GET /fundInfo/detail` | 接口名：`获取基金信息详情` | 函数：`fundInfoDetail` | API文件：`src/api/mujijin/index.js:87` | 来源组件：`src/views/fundPlat/Contributions/components/update.vue`

### 基金业绩
- 组件文件：`src/views/fundPlat/fundPerformance/components/lineBar2.vue`, `src/views/fundPlat/fundPerformance1/components/lineBar2.vue`, `src/views/fundPlat/fundPerformance/index.vue`, `src/views/fundPlat/fundPerformance1/index.vue`, `src/views/fundPlat/fundPerformance/components/update.vue`, `src/views/fundPlat/fundPerformance1/components/update.vue`, `src/api/jincai/fundPlat/apiServer.js`
- `POST /performance/chart` | 接口名：`基金业绩图表` | 函数：`performanceChart` | API文件：`src/api/ei-web/fundDetail.js:360` | 来源组件：`src/views/fundPlat/fundPerformance/components/lineBar2.vue`、`src/views/fundPlat/fundPerformance1/components/lineBar2.vue`
- `POST /performance/list` | 接口名：`基金业绩列表` | 函数：`performanceList` | API文件：`src/api/ei-web/fundDetail.js:323` | 来源组件：`src/views/fundPlat/fundPerformance/index.vue`、`src/views/fundPlat/fundPerformance1/index.vue`
- `DELETE /performance/delete/{param}` | 接口名：`删除基金业绩` | 函数：`performanceDelete` | API文件：`src/api/ei-web/fundDetail.js:346` | 来源组件：`src/views/fundPlat/fundPerformance/index.vue`、`src/views/fundPlat/fundPerformance1/index.vue`
- `POST /proj/list` | 接口名：`项目列表` | 函数：`projList` | API文件：`src/api/project/index.js:4` | 来源组件：`src/views/fundPlat/fundPerformance/index.vue`、`src/views/fundPlat/fundPerformance1/index.vue`
- `POST /performance/add` | 接口名：`新增基金业绩` | 函数：`performanceAdd` | API文件：`src/api/ei-web/fundDetail.js:331` | 来源组件：`src/views/fundPlat/fundPerformance/components/update.vue`、`src/views/fundPlat/fundPerformance1/components/update.vue`
- `GET /performance/detail/{param}` | 接口名：`获取基金业绩详情` | 函数：`performanceDetail` | API文件：`src/api/ei-web/fundDetail.js:339` | 来源组件：`src/views/fundPlat/fundPerformance/components/update.vue`、`src/views/fundPlat/fundPerformance1/components/update.vue`
- `GET /performance/init` | 接口名：`获取基金业绩回收金额和投资金额` | 函数：`performanceInit` | API文件：`src/api/ei-web/fundDetail.js:353` | 来源组件：`src/views/fundPlat/fundPerformance/components/update.vue`、`src/views/fundPlat/fundPerformance1/components/update.vue`
- `GET /selectFpThreemeetingInfo` | 接口名：`投基金，投项目--投后事项--分页查询` | 函数：`selectFpThreemeetingInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:602` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST /addFpThreemeetingInfo` | 接口名：`投基金，投项目--投后事项--新增` | 函数：`addFpThreemeetingInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:613` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST /updateFpThreemeetingInfo` | 接口名：`投基金，投项目--投后事项--修改` | 函数：`updateFpThreemeetingInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:621` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST /deleteFpThreemeetingInfo` | 接口名：`投基金，投项目--投后事项--删除` | 函数：`deleteFpThreemeetingInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:629` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`

### 已投基金
- 组件文件：`src/views/fundPlat/investSub/index.vue`
- `POST /proj/projInFundList` | 接口名：`基金里子基金列表/股权项目列表` | 函数：`projInFundList` | API文件：`src/api/mujijin/index.js:376` | 来源组件：`src/views/fundPlat/investSub/index.vue`
- `GET /proj/fundOverview` | 接口名：`子基金/股权项目数据概览` | 函数：`fundOverview` | API文件：`src/api/mujijin/index.js:383` | 来源组件：`src/views/fundPlat/investSub/index.vue`

### 已投项目
- 组件文件：`src/views/fundPlat/equityProj/index.vue`, `src/api/ei-web/inveSituation.js`
- `POST /proj/projInFundList` | 接口名：`基金里子基金列表/股权项目列表` | 函数：`projInFundList` | API文件：`src/api/mujijin/index.js:376` | 来源组件：`src/views/fundPlat/equityProj/index.vue`
- `GET /proj/fundOverview` | 接口名：`子基金/股权项目数据概览` | 函数：`fundOverview` | API文件：`src/api/mujijin/index.js:383` | 来源组件：`src/views/fundPlat/equityProj/index.vue`
- `GET /contractOther/list` | 接口名：`协议关键条款及协议执行情况列表` | 函数：`contractOtherList` | API文件：`src/api/ei-web/inveSituation.js:4` | 来源组件：`src/api/ei-web/inveSituation.js`
- `GET /contractOther/afterlist` | 接口名：`投资协议执行情况 -列表` | 函数：`contractOtherAfterlist` | API文件：`src/api/ei-web/inveSituation.js:13` | 来源组件：`src/api/ei-web/inveSituation.js`
- `POST /contractOther/add` | 接口名：`新增协议关键条款及协议执行情况` | 函数：`contractOtherAdd` | API文件：`src/api/ei-web/inveSituation.js:21` | 来源组件：`src/api/ei-web/inveSituation.js`
- `POST /contractOther/update` | 接口名：`新增协议关键条款及协议执行情况` | 函数：`contractOtherUpdate` | API文件：`src/api/ei-web/inveSituation.js:30` | 来源组件：`src/api/ei-web/inveSituation.js`
- `DELETE /contractOther/delete/{param}` | 接口名：`删除协议关键条款` | 函数：`contractOtherDel` | API文件：`src/api/ei-web/inveSituation.js:38` | 来源组件：`src/api/ei-web/inveSituation.js`
- `GET /contractOther/detail/{param}` | 接口名：`获取详情` | 函数：`contractOtherDetail` | API文件：`src/api/ei-web/inveSituation.js:44` | 来源组件：`src/api/ei-web/inveSituation.js`
- `POST /contractOther/check` | 接口名：`检查出资人是否存在` | 函数：`contractOtherCheck` | API文件：`src/api/ei-web/inveSituation.js:51` | 来源组件：`src/api/ei-web/inveSituation.js`

### 招商引资
- 组件文件：`src/views/fundPlat/attractInvestment/index.vue`, `src/views/fundPlat/attract/index.vue`
- `GET /proj/attractOverview` | 接口名：`招商引资数据概览` | 函数：`attractOverview` | API文件：`src/api/mujijin/index.js:390` | 来源组件：`src/views/fundPlat/attractInvestment/index.vue`
- `POST /proj/attractProjInFundList` | 接口名：`基金里招商引资项目列表` | 函数：`attractProjInFundList` | API文件：`src/api/mujijin/index.js:397` | 来源组件：`src/views/fundPlat/attractInvestment/index.vue`
- `POST /person/list` | 接口名：`人才引进数据表列表` | 函数：`personList` | API文件：`src/api/ei-web/reinvestment.js:75` | 来源组件：`src/views/fundPlat/attract/index.vue`
- `POST /person/add` | 接口名：`新增人才引进数据表` | 函数：`personAdd` | API文件：`src/api/ei-web/reinvestment.js:82` | 来源组件：`src/views/fundPlat/attract/index.vue`
- `DELETE /person/delete/{param}` | 接口名：`删除人才引进数据表` | 函数：`personDel` | API文件：`src/api/ei-web/reinvestment.js:89` | 来源组件：`src/views/fundPlat/attract/index.vue`
- `POST /proj/outerList` | 接口名：`外部项目列表` | 函数：`outerList` | API文件：`src/api/ei-web/externalProj.js:201` | 来源组件：`src/views/fundPlat/attract/index.vue`

### 返投项目
- 组件文件：`src/views/fundPlat/reinvestProj/index.vue`, `src/api/ei-web/fundDetail.js`
- `POST /backfill/lastSuccessDetail` | 接口名：`基金最近一条审核成功的返投认定详情列表` | 函数：`lastSuccessDetail` | API文件：`src/api/mujijin/index.js:404` | 来源组件：`src/views/fundPlat/reinvestProj/index.vue`
- `POST /backfill/lastSuccessOverview` | 接口名：`基金最近一条审核成功的返投认定数据预览` | 函数：`lastSuccessOverview` | API文件：`src/api/mujijin/index.js:411` | 来源组件：`src/views/fundPlat/reinvestProj/index.vue`
- `GET /fundAnalysisReportList` | 接口名：`基金定期报告列表` | 函数：`fundAnalysisReportList` | API文件：`src/api/ei-web/fundDetail.js:161` | 来源组件：`src/api/ei-web/fundDetail.js`

### 我方定期估值
- 未在对应组件文件中识别到直接 import 的 `src/api` 接口。

### 委派人员管理
- 组件文件：`src/views/fundPlat/personnelAssignment/index.vue`, `src/views/fundPlat/personnelAssignment/components/update.vue`, `src/api/ei-web/perform.js`, `src/api/ei-web/personnelAssignment.js`, `src/api/eid-web/request.js`, `src/api/jincai/apiServer.js`
- `GET /dispatchReport/list` | 接口名：`人员委派数据表列表` | 函数：`dispatchReportList` | API文件：`src/api/ei-web/perform.js:3` | 来源组件：`src/api/ei-web/perform.js`
- `POST /dispatchReport/add` | 接口名：`新增人员委派数据表` | 函数：`dispatchReportAdd` | API文件：`src/api/ei-web/perform.js:11` | 来源组件：`src/api/ei-web/perform.js`
- `GET /dispatchReport/detail/{param}` | 接口名：`获取人员委派数据表详情` | 函数：`dispatchReportDetail` | API文件：`src/api/ei-web/perform.js:27` | 来源组件：`src/api/ei-web/perform.js`
- `DELETE /dispatchReport/delete/{param}` | 接口名：`删除人员委派数据表` | 函数：`dispatchReportDelete` | API文件：`src/api/ei-web/perform.js:34` | 来源组件：`src/api/ei-web/perform.js`
- `GET /dispatch/selectEntByDispatchUserId` | 接口名：`根据派遣用户ID查询企业` | 函数：`selectEntByDispatchUserId` | API文件：`src/api/ei-web/perform.js:41` | 来源组件：`src/api/ei-web/perform.js`
- `GET /dispatch/selectPostByEntId` | 接口名：`根据派遣人员和企业ID获取岗位信息` | 函数：`selectPostByEntId` | API文件：`src/api/ei-web/perform.js:49` | 来源组件：`src/api/ei-web/perform.js`
- `GET /dispatch/selectDispatchYearByPostType` | 接口名：`根据人员、企业、岗位获取派遣年度信息` | 函数：`selectDispatchYearByPostType` | API文件：`src/api/ei-web/perform.js:57` | 来源组件：`src/api/ei-web/perform.js`
- `GET /dispatch/selectDispatchSessionByYear` | 接口名：`根据人员、企业、岗位、年度获取界数信息` | 函数：`selectDispatchSessionByYear` | API文件：`src/api/ei-web/perform.js:65` | 来源组件：`src/api/ei-web/perform.js`
- `POST /dispatch/add` | 接口名：`新增人员委派数据表` | 函数：`dispatchAdd` | API文件：`src/api/ei-web/personnelAssignment.js:4` | 来源组件：`src/api/ei-web/personnelAssignment.js`、`src/views/fundPlat/personnelAssignment/components/update.vue`
- `POST /dispatch/update` | 接口名：`修改人员委派数据表` | 函数：`dispatchUpdate` | API文件：`src/api/ei-web/personnelAssignment.js:13` | 来源组件：`src/api/ei-web/personnelAssignment.js`
- `DELETE /dispatch/delete/{param}` | 接口名：`删除人员委派数据表` | 函数：`dispatchDelete` | API文件：`src/api/ei-web/personnelAssignment.js:21` | 来源组件：`src/api/ei-web/personnelAssignment.js`、`src/views/fundPlat/personnelAssignment/index.vue`
- `GET /dispatch/list` | 接口名：`人员委派数据表列表` | 函数：`dispatchList` | API文件：`src/api/ei-web/personnelAssignment.js:28` | 来源组件：`src/api/ei-web/personnelAssignment.js`、`src/views/fundPlat/personnelAssignment/index.vue`
- `GET /dispatch/detail/{param}` | 接口名：`获取人员委派数据表详情` | 函数：`dispatchDetail` | API文件：`src/api/ei-web/personnelAssignment.js:36` | 来源组件：`src/api/ei-web/personnelAssignment.js`、`src/views/fundPlat/personnelAssignment/index.vue`、`src/views/fundPlat/personnelAssignment/components/update.vue`
- `GET /report/getReportList` | 接口名：`基金定期报告列表` | 函数：`getReportList` | API文件：`src/api/eid-web/request.js:362` | 来源组件：`src/api/eid-web/request.js`
- `POST /fundAnalysisReport/save` | 接口名：`基金分析报告新增` | 函数：`fundAnalysisReportSave` | API文件：`src/api/eid-web/request.js:370` | 来源组件：`src/api/eid-web/request.js`
- `GET /getReportDetail/{param}` | 接口名：`基金分析报告详细信息` | 函数：`getReportDetail` | API文件：`src/api/eid-web/request.js:378` | 来源组件：`src/api/eid-web/request.js`
- `GET /fundAnalysisReport/delete/{param}` | 接口名：`删除` | 函数：`fundAnalysisReportDel` | API文件：`src/api/eid-web/request.js:386` | 来源组件：`src/api/eid-web/request.js`
- `POST /fundAnalysisReport/update/{param}` | 接口名：`基金分析报告修改` | 函数：`fundAnalysisReportUpdate` | API文件：`src/api/jincai/apiServer.js:70` | 来源组件：`src/api/jincai/apiServer.js`
- `POST /fundAnalysisReport/add` | 接口名：`基金分析报告新增` | 函数：`fundAnalysisReport` | API文件：`src/api/jincai/apiServer.js:476` | 来源组件：`src/api/jincai/apiServer.js`
- `GET /epValueRpt/detail/{param}` | 接口名：`定期分析报告详细信息` | 函数：`epValuRptDetail` | API文件：`src/api/jincai/apiServer.js:958` | 来源组件：`src/api/jincai/apiServer.js`
- `POST /fundMcInfoList` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/ei-web/McInfo.js:20` | 来源组件：`src/views/fundPlat/personnelAssignment/index.vue`
- `POST /fundInfo/allFundList` | 接口名：`基金信息列表` | 函数：`allFundList` | API文件：`src/api/mujijin/index.js:21` | 来源组件：`src/views/fundPlat/personnelAssignment/components/update.vue`

### 协议执行情况
- 组件文件：`src/views/fundPlat/inveSituation/index.vue`, `src/views/fundPlat/inveSituation/voteForm.vue`
- `GET /contractOther/list` | 接口名：`协议关键条款及协议执行情况列表` | 函数：`contractOtherList` | API文件：`src/api/ei-web/inveSituation.js:4` | 来源组件：`src/views/fundPlat/inveSituation/index.vue`
- `POST /contractOther/add` | 接口名：`新增协议关键条款及协议执行情况` | 函数：`contractOtherAdd` | API文件：`src/api/ei-web/inveSituation.js:21` | 来源组件：`src/views/fundPlat/inveSituation/index.vue`
- `DELETE /contractOther/delete/{param}` | 接口名：`删除协议关键条款` | 函数：`contractOtherDel` | API文件：`src/api/ei-web/inveSituation.js:38` | 来源组件：`src/views/fundPlat/inveSituation/index.vue`
- `GET /contractOther/detail/{param}` | 接口名：`获取详情` | 函数：`contractOtherDetail` | API文件：`src/api/ei-web/inveSituation.js:44` | 来源组件：`src/views/fundPlat/inveSituation/voteForm.vue`
- `POST /contractOther/check` | 接口名：`检查出资人是否存在` | 函数：`contractOtherCheck` | API文件：`src/api/ei-web/inveSituation.js:51` | 来源组件：`src/views/fundPlat/inveSituation/voteForm.vue`
- `GET /contractFile/listAggree` | 接口名：`投资协议数据表列表` | 函数：`contractFilelistAggree` | API文件：`src/api/ei-web/projPart.js:823` | 来源组件：`src/views/fundPlat/inveSituation/voteForm.vue`
- `GET /contractFile/detail/{param}` | 接口名：`获取项目合同文件信息详情` | 函数：`contractFiledetail` | API文件：`src/api/ei-web/projPart.js:858` | 来源组件：`src/views/fundPlat/inveSituation/voteForm.vue`

### 投后事项
- 组件文件：`src/views/fundPlat/afterVote/index.vue`, `src/views/fundPlat/afterVote/voteForm.vue`
- `POST /afterVote/afterList` | 接口名：`列表` | 函数：`afterList` | API文件：`src/api/ei-web/afterVote.js:10` | 来源组件：`src/views/fundPlat/afterVote/index.vue`
- `POST /afterVote/addAfterVote` | 接口名：`基金-投后表决事项新增、编辑` | 函数：`addAfterVote` | API文件：`src/api/ei-web/afterVote.js:25` | 来源组件：`src/views/fundPlat/afterVote/index.vue`
- `GET /afterVote/fundDetail/{param}` | 接口名：`基金-投后投委会详情` | 函数：`afterDetail` | API文件：`src/api/ei-web/afterVote.js:54` | 来源组件：`src/views/fundPlat/afterVote/index.vue`、`src/views/fundPlat/afterVote/voteForm.vue`
- `DELETE /afterVote/fundDelete/{param}` | 接口名：`删除` | 函数：`fundDelete` | API文件：`src/api/ei-web/afterVote.js:73` | 来源组件：`src/views/fundPlat/afterVote/index.vue`
- `GET /fundSeal/page` | 接口名：`用印申请表列表` | 函数：`fundSealPage` | API文件：`src/api/ei-web/afterVote.js:104` | 来源组件：`src/views/fundPlat/afterVote/voteForm.vue`
- `GET /fund/initAfter` | 接口名：`基金投后表决事项` | 函数：`fundInitAfter` | API文件：`src/api/ei-web/afterVote.js:111` | 来源组件：`src/views/fundPlat/afterVote/voteForm.vue`

### 定期报告
- 组件文件：`src/views/fundPlat/periodicRep/index.vue`, `src/api/ei-web/afterReport.js`
- `GET /taskFill/detail/{param}` | 接口名：`任务填报详情` | 函数：`taskDetail` | API文件：`src/api/ei-web/taskFill.js:17` | 来源组件：`src/views/fundPlat/periodicRep/index.vue`
- `GET /epValueRpt/list` | 接口名：`定期分析报告分页` | 函数：`epValuRptList` | API文件：`src/api/ei-web/externalProj.js:181` | 来源组件：`src/views/fundPlat/periodicRep/index.vue`
- `POST /epValueRpt/add` | 接口名：`保存定期分析报告` | 函数：`saveEpValuRptInfo` | API文件：`src/api/ei-web/externalProj.js:188` | 来源组件：`src/views/fundPlat/periodicRep/index.vue`
- `POST /epValueRpt/delete/{param}` | 接口名：`删除定期分析报告` | 函数：`deleteEpValuRpt` | API文件：`src/api/ei-web/externalProj.js:195` | 来源组件：`src/views/fundPlat/periodicRep/index.vue`
- `POST /afterReport/list` | 接口名：`投后管理报告列表` | 函数：`afterReportList` | API文件：`src/api/ei-web/afterReport.js:22` | 来源组件：`src/api/ei-web/afterReport.js`
- `GET /afterReport/generateFund/{param}` | 接口名：`根据基金id获取基金投后报告` | 函数：`afterReportGenerateFund` | API文件：`src/api/ei-web/afterReport.js:31` | 来源组件：`src/api/ei-web/afterReport.js`
- `GET /afterReport/detail/{param}` | 接口名：`获取投后管理报告详情` | 函数：`afterReportDetail` | API文件：`src/api/ei-web/afterReport.js:39` | 来源组件：`src/api/ei-web/afterReport.js`
- `POST /afterReport/add` | 接口名：`新增投后管理报告` | 函数：`afterReportAdd` | API文件：`src/api/ei-web/afterReport.js:48` | 来源组件：`src/api/ei-web/afterReport.js`
- `GET /afterReport/sendNotice` | 接口名：`投后报告上次终版报告后发送知会` | 函数：`sendNotice` | API文件：`src/api/ei-web/afterReport.js:55` | 来源组件：`src/api/ei-web/afterReport.js`
- `GET /afterReport/exportCompanyReport` | 接口名：`导出企业投后管理报告` | 函数：`afterReportExportCompanyReport` | API文件：`src/api/ei-web/afterReport.js:62` | 来源组件：`src/api/ei-web/afterReport.js`
- `DELETE /afterReport/delete/{param}` | 接口名：`删除投后管理报告` | 函数：`afterReportDelete` | API文件：`src/api/ei-web/afterReport.js:72` | 来源组件：`src/api/ei-web/afterReport.js`
- `GET /afterReport/generateCompany` | 接口名：`根据企业id  生成企业投后报告数据` | 函数：`afterReportGenerateCompany` | API文件：`src/api/ei-web/afterReport.js:81` | 来源组件：`src/api/ei-web/afterReport.js`

### 投后管理报告
- 组件文件：`src/views/fundPlat/afterInvestment/index.vue`, `src/views/fundPlat/afterInvestment/voteForm.vue`
- `POST /afterReport/list` | 接口名：`投后管理报告列表` | 函数：`afterReportList` | API文件：`src/api/ei-web/afterReport.js:22` | 来源组件：`src/views/fundPlat/afterInvestment/index.vue`
- `POST /afterReport/add` | 接口名：`新增投后管理报告` | 函数：`afterReportAdd` | API文件：`src/api/ei-web/afterReport.js:48` | 来源组件：`src/views/fundPlat/afterInvestment/index.vue`
- `GET /afterReport/sendNotice` | 接口名：`投后报告上次终版报告后发送知会` | 函数：`sendNotice` | API文件：`src/api/ei-web/afterReport.js:55` | 来源组件：`src/views/fundPlat/afterInvestment/index.vue`
- `GET /afterReport/exportCompanyReport` | 接口名：`导出企业投后管理报告` | 函数：`afterReportExportCompanyReport` | API文件：`src/api/ei-web/afterReport.js:62` | 来源组件：`src/views/fundPlat/afterInvestment/index.vue`
- `DELETE /afterReport/delete/{param}` | 接口名：`删除投后管理报告` | 函数：`afterReportDelete` | API文件：`src/api/ei-web/afterReport.js:72` | 来源组件：`src/views/fundPlat/afterInvestment/index.vue`
- `GET /afterReport/generateFund/{param}` | 接口名：`根据基金id获取基金投后报告` | 函数：`afterReportGenerateFund` | API文件：`src/api/ei-web/afterReport.js:31` | 来源组件：`src/views/fundPlat/afterInvestment/voteForm.vue`
- `GET /afterReport/detail/{param}` | 接口名：`获取投后管理报告详情` | 函数：`afterReportDetail` | API文件：`src/api/ei-web/afterReport.js:39` | 来源组件：`src/views/fundPlat/afterInvestment/voteForm.vue`

### 基金分配
- 组件文件：`src/views/fundPlat/fundallocation/index.vue`, `src/views/fundPlat/fundallocation/components/update.vue`, `src/views/fundPlat/fundallocation/components/updatedetail.vue`
- `POST /accountDetail/list` | 接口名：`基金分配列表` | 函数：`accountDetaillist` | API文件：`src/api/zijijin/index.js:219` | 来源组件：`src/views/fundPlat/fundallocation/index.vue`
- `GET /accountDetail/totalDetail` | 接口名：`详情` | 函数：`accountTotal` | API文件：`src/api/zijijin/index.js:226` | 来源组件：`src/views/fundPlat/fundallocation/index.vue`
- `GET /accountDetail/delete` | 接口名：`删除` | 函数：`accountDetailDel` | API文件：`src/api/zijijin/index.js:420` | 来源组件：`src/views/fundPlat/fundallocation/index.vue`
- `GET /allocation/detailAllocation/{param}` | 接口名：`获取基金分配详情` | 函数：`allocationdetailAllocation` | API文件：`src/api/ei-web/projPart.js:1308` | 来源组件：`src/views/fundPlat/fundallocation/index.vue`
- `POST /inveDetail/list` | 接口名：`列表` | 函数：`inveDetaillist` | API文件：`src/api/zijijin/index.js:242` | 来源组件：`src/views/fundPlat/fundallocation/components/update.vue`、`src/views/fundPlat/fundallocation/components/updatedetail.vue`
- `POST /accountDetail/add` | 接口名：`新增` | 函数：`accountDetailAdd` | API文件：`src/api/ei-web/projPart.js:1239` | 来源组件：`src/views/fundPlat/fundallocation/components/update.vue`
- `POST /accountDetail/update` | 接口名：`编辑` | 函数：`accountDetailUpdate` | API文件：`src/api/ei-web/projPart.js:1246` | 来源组件：`src/views/fundPlat/fundallocation/components/update.vue`
- `GET /accountDetail/detail` | 接口名：`详情` | 函数：`accountDetail` | API文件：`src/api/ei-web/projPart.js:1314` | 来源组件：`src/views/fundPlat/fundallocation/components/update.vue`、`src/views/fundPlat/fundallocation/components/updatedetail.vue`
- `POST /allocation/addAllocation` | 接口名：`新增基金分配` | 函数：`allocationaddAllocation` | API文件：`src/api/ei-web/projPart.js:1232` | 来源组件：`src/views/fundPlat/fundallocation/components/updatedetail.vue`

### 退出决策
- 组件文件：`src/api/jincai/fundPlat/apiServer.js`
- `POST /addfundQuitApplyList` | 接口名：`新增退出決策` | 函数：`addfundQuitApplyList` | API文件：`src/api/jincai/fundPlat/apiServer.js:517` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `GET /selectfundQuitApplyList` | 接口名：`分页查询退出決策` | 函数：`selectfundQuitApplyList` | API文件：`src/api/jincai/fundPlat/apiServer.js:507` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `GET /selectfundQuitApplyDetail` | 接口名：`获取退出決策详情` | 函数：`selectfundQuitApplyDetail` | API文件：`src/api/jincai/fundPlat/apiServer.js:594` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST /updatefundQuitApplyList` | 接口名：`修改退出決策` | 函数：`updatefundQuitApplyList` | API文件：`src/api/jincai/fundPlat/apiServer.js:533` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`

### 文件库
- 组件文件：`src/views/fundPlat/mujijin/component/baseChangeRecord.vue`
- `POST /handleRecord/list` | 接口名：`变更记录列表` | 函数：`recordList` | API文件：`src/api/mujijin/index.js:309` | 来源组件：`src/views/fundPlat/mujijin/component/baseChangeRecord.vue`
