# 基金接口总清单

> 说明：本文件由 api_code_auto skill 脚本追加生成。若需要再走 api_doc_tool，可使用同目录下的 all_api_doc_tool_input.txt。

# 基金管理（新增基金接口清单）

## 说明
- 按固定链路追踪：router/FundManage -> entryPage.vue -> holdFund(index.vue) -> AddDialog -> FormPage。
- 新增基金场景默认额外下钻 AddDialog 直接引用的本地表单组件一层。

## 入口文件
- `src/router/index.js`
- `src/views/fundPlat/mujijin/entryPage.vue`
- `src/views/fundPlat/mujijin/index.vue`
- `src/views/fundPlat/mujijin/component/addFund/AddDialog.vue`

## 模块接口

### 新增基金
- 组件文件：`src/views/fundPlat/mujijin/component/addFund/AddDialog.vue`, `src/views/fundPlat/mujijin/component/addFund/FormPage.vue`, `src/views/fundPlat/mujijin/component/addFund/Select.vue`, `src/api/ei-web/common.js`
- `POST /fundInfo/add` | 接口名：`新增基金信息` | 函数：`fundInfoSave` | API文件：`src/api/mujijin/index.js:71` | 来源组件：`src/views/fundPlat/mujijin/component/addFund/AddDialog.vue`
- `POST /fundInfo/list` | 接口名：`基金信息列表` | 函数：`fundInfoList` | API文件：`src/api/mujijin/index.js:12` | 来源组件：`src/views/fundPlat/mujijin/component/addFund/FormPage.vue`
- `POST proj/funderList` | 接口名：`项目出资主体列表` | 函数：`projfunderList` | API文件：`src/api/mujijin/index.js:63` | 来源组件：`src/views/fundPlat/mujijin/component/addFund/FormPage.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 基金管理人
- 组件文件：`src/views/fundPlat/mujijin/component/addFund/AddDialog.vue`, `src/views/fundPlat/mujijin/component/addFund/FormPage.vue`, `src/views/fundPlat/mujijin/component/addFund/Select.vue`, `src/api/ei-web/McInfo.js`, `src/api/ei-web/fundDetail.js`, `src/api/ei-web/projPart.js`, `src/api/jincai/apiServer.js`
- `POST /fundMcInfo/add` | 接口名：`基金管理人新增` | 函数：`fundMcInfoAdd` | API文件：`src/api/ei-web/McInfo.js:4` | 来源组件：`src/api/ei-web/McInfo.js`
- `POST /fundMc/check` | 接口名：`检查管理人人是否存在` | 函数：`fundMcCheck` | API文件：`src/api/ei-web/McInfo.js:11` | 来源组件：`src/api/ei-web/McInfo.js`
- `POST /fundMcInfoList` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/ei-web/McInfo.js:20` | 来源组件：`src/api/ei-web/McInfo.js`
- `POST /fundMcInfo/update` | 接口名：`基金管理人编辑` | 函数：`fundMcInfoUpdate` | API文件：`src/api/ei-web/McInfo.js:43` | 来源组件：`src/api/ei-web/McInfo.js`
- `GET /fundMcInfo/detail` | 接口名：`基金管理人详情` | 函数：`fundMcInfoDetail` | API文件：`src/api/ei-web/McInfo.js:52` | 来源组件：`src/api/ei-web/McInfo.js`
- `POST /manageTeam/list` | 接口名：`列表` | 函数：`manageList` | API文件：`src/api/ei-web/fundDetail.js:368` | 来源组件：`src/api/ei-web/fundDetail.js`
- `POST /manageTeam/add` | 接口名：`新增` | 函数：`manageAdd` | API文件：`src/api/ei-web/fundDetail.js:376` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /manageTeam/detail/${id}` | 接口名：`获取详情` | 函数：`manageDetail` | API文件：`src/api/ei-web/fundDetail.js:384` | 来源组件：`src/api/ei-web/fundDetail.js`
- `DELETE /manageTeam/delete/${id}` | 接口名：`删除` | 函数：`manageDelete` | API文件：`src/api/ei-web/fundDetail.js:391` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /fundMc/projObjectList` | 接口名：`企业获取项目列表` | 函数：`projObjectList` | API文件：`src/api/ei-web/projPart.js:1069` | 来源组件：`src/api/ei-web/projPart.js`
- `GET ${api.urlApi}fundMcInfoList?pageSize=${
        params.pageSize ? params.pageSize : '10'
      }&currPage=${params.currPage ? params.currPage : '1'}&mcName=${
        params.mcName ? params.mcName : ''
      }&type=${params.type ? params.type : ''}` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/jincai/apiServer.js:213` | 来源组件：`src/api/jincai/apiServer.js`

# 基金管理（基金详情接口清单）

## 说明
- 仅统计 dueDiligence/index.vue 中未注释、且路径位于 src/views/fundPlat 的组件。
- 一级模块固定归到基金管理；二级模块使用页面 Title/value-title，接口名仍取后端 @ApiOperation(value)。
- 默认只统计对应组件文件里直接 import 的 @/api 接口，不递归其子组件。

## 入口文件
- `src/views/fundPlat/dueDiligence/index.vue`

## 模块接口

### 基本信息
- 组件文件：`src/views/fundPlat/mujijin/component/View.vue`, `src/views/fundPlat/mujijin/component/Modify.vue`, `src/views/fundPlat/mujijin/component/addFund/Select.vue`, `src/api/ei-web/common.js`, `src/api/ei-web/fundDetail.js`, `src/api/ei-web/projPart.js`, `src/api/mujijin/index.js`, `src/api/project/index.js`, `src/api/zijijin/index.js`
- `POST /fundInfo/add` | 接口名：`新增基金信息` | 函数：`fundInfoSave` | API文件：`src/api/mujijin/index.js:71` | 来源组件：`src/views/fundPlat/mujijin/component/View.vue`、`src/views/fundPlat/mujijin/component/Modify.vue`、`src/api/mujijin/index.js`
- `GET /fundInfo/detail?fundId=${id}` | 接口名：`获取基金信息详情` | 函数：`fundInfoDetail` | API文件：`src/api/mujijin/index.js:87` | 来源组件：`src/views/fundPlat/mujijin/component/View.vue`、`src/views/fundPlat/mujijin/component/Modify.vue`、`src/api/mujijin/index.js`
- `POST /fundMcInfoList` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/ei-web/McInfo.js:20` | 来源组件：`src/views/fundPlat/mujijin/component/View.vue`、`src/views/fundPlat/mujijin/component/Modify.vue`
- `POST ${api.urlApi}BPI/FUND/saveEntBaseInfo` | 接口名：`保存企业详细信息` | 函数：`saveEntBaseInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:339` | 来源组件：`src/views/fundPlat/mujijin/component/View.vue`、`src/views/fundPlat/mujijin/component/Modify.vue`
- `POST /fundInfo/list` | 接口名：`基金信息列表` | 函数：`fundInfoList` | API文件：`src/api/mujijin/index.js:12` | 来源组件：`src/views/fundPlat/mujijin/component/Modify.vue`、`src/api/mujijin/index.js`
- `POST proj/funderList` | 接口名：`项目出资主体列表` | 函数：`projfunderList` | API文件：`src/api/mujijin/index.js:63` | 来源组件：`src/views/fundPlat/mujijin/component/Modify.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `GET /entBaseInfo/entInfoByEntId/${enteId}` | 接口名：`获取企业基本信息` | 函数：`entInfoByEntId` | API文件：`src/api/ei-web/fundDetail.js:300` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /fundInfo/cashRegister/${id}` | 接口名：`获取基金现金流登记详细信息` | 函数：`fundInfocashRegister` | API文件：`src/api/ei-web/projPart.js:145` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /fundInfo/saveCashRegister` | 接口名：`基金现金流登记保存` | 函数：`fundInfosaveCashRegister` | API文件：`src/api/ei-web/projPart.js:1763` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /fundInfo/allFundList` | 接口名：`基金信息列表` | 函数：`allFundList` | API文件：`src/api/mujijin/index.js:21` | 来源组件：`src/api/mujijin/index.js`
- `POST fundInfo/cashRegisterList` | 接口名：`基金现金流登记列表` | 函数：`fundInfocashRegisterList` | API文件：`src/api/mujijin/index.js:28` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/addSubFund` | 接口名：`修改专项子基金` | 函数：`addSubFund` | API文件：`src/api/mujijin/index.js:79` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/updateStatus` | 接口名：`更新基金状态` | 函数：`fundInfoupdateStatus` | API文件：`src/api/mujijin/index.js:102` | 来源组件：`src/api/mujijin/index.js`
- `GET fundInfo/getHeadInfo/${id}` | 接口名：`获取基金头部信息` | 函数：`fundHeadInfo` | API文件：`src/api/mujijin/index.js:303` | 来源组件：`src/api/mujijin/index.js`
- `DELETE /fundInfo/deleteInfo/${fundId}` | 接口名：`删除基金` | 函数：`fundDelete` | API文件：`src/api/project/index.js:262` | 来源组件：`src/api/project/index.js`
- `POST /fundInfo/subList` | 接口名：`子基金列表` | 函数：`fundInfoSubList` | API文件：`src/api/zijijin/index.js:11` | 来源组件：`src/api/zijijin/index.js`
- `GET /fundInfo/subDetail` | 接口名：`获取基金信息详情` | 函数：`childFundDetail` | API文件：`src/api/zijijin/index.js:37` | 来源组件：`src/api/zijijin/index.js`

### 关键人士锁定
- 组件文件：`src/api/jincai/apiServer.js`
- `POST ${api.urlApi}lock/saveLockInfo` | 接口名：`保存基金幕资明细信息` | 函数：`saveLockInfo` | API文件：`src/api/jincai/apiServer.js:1221` | 来源组件：`src/api/jincai/apiServer.js`
- `GET ${api.urlApi}lock/getLockList?fundId=${params.fundId}&pageSize=${params.pageSize}&currPage=${params.currPage}` | 接口名：`关键人事锁定` | 函数：`getLockList` | API文件：`src/api/jincai/apiServer.js:1229` | 来源组件：`src/api/jincai/apiServer.js`
- `GET ${api.urlApi}lock/lockInfoDetail?fundId=${params.fundId}` | 接口名：`详情` | 函数：`lockInfoDetail` | API文件：`src/api/jincai/apiServer.js:1237` | 来源组件：`src/api/jincai/apiServer.js`

### 申请材料
- 组件文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundFileFilingController.java`
- `POST /fundFileFiling/list` | 接口名：`基金附件备案表列表` | 函数：`list` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundFileFilingController.java:79` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundFileFilingController.java`
- `POST /fundFileFiling/save` | 接口名：`保存基金附件备案表` | 函数：`save` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundFileFilingController.java:105` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundFileFilingController.java`
- `GET /fundFileFiling/{id}` | 接口名：`获取基金附件备案表详情` | 函数：`detail` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundFileFilingController.java:163` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundFileFilingController.java`
- `DELETE /fundFileFiling/delete` | 接口名：`删除基金附件备案表` | 函数：`delete` | API文件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundFileFilingController.java:192` | 来源组件：`D:/Auto_Testing/Project_Purvar/HZZB/ei-parent/ei-service/src/main/java/com/purvar/petou/ei/controller/FundFileFilingController.java`

### 账户信息
- 组件文件：`src/views/fundPlat/AccountInfo/index.vue`, `src/views/fundPlat/AccountInfo/components/tableList.vue`, `src/views/fundPlat/AccountInfo/components/dialog.vue`, `src/views/fundPlat/AccountInfo/components/formPage.vue`
- `GET /bank/detail/${id}` | 接口名：`获取银行信息表详情` | 函数：`bankDetail` | API文件：`src/api/ei-web/accountInfo.js:24` | 来源组件：`src/views/fundPlat/AccountInfo/components/dialog.vue`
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
- `GET /manageTeam/detail/${id}` | 接口名：`获取详情` | 函数：`manageDetail` | API文件：`src/api/ei-web/fundDetail.js:384` | 来源组件：`src/api/ei-web/fundDetail.js`
- `DELETE /manageTeam/delete/${id}` | 接口名：`删除` | 函数：`manageDelete` | API文件：`src/api/ei-web/fundDetail.js:391` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /fundMc/projObjectList` | 接口名：`企业获取项目列表` | 函数：`projObjectList` | API文件：`src/api/ei-web/projPart.js:1069` | 来源组件：`src/api/ei-web/projPart.js`
- `GET ${api.urlApi}fundMcInfoList?pageSize=${
        params.pageSize ? params.pageSize : '10'
      }&currPage=${params.currPage ? params.currPage : '1'}&mcName=${
        params.mcName ? params.mcName : ''
      }&type=${params.type ? params.type : ''}` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/jincai/apiServer.js:213` | 来源组件：`src/api/jincai/apiServer.js`

### 投资人信息
- 组件文件：`src/views/fundPlat/InvestorInformation/index.vue`, `src/views/fundPlat/InvestorInformation/components/update.vue`, `src/views/fundPlat/InvestorInformation/components/updatedetail.vue`, `src/api/ei-web/surveyPlan.js`
- `POST /inveDetail/list` | 接口名：`列表` | 函数：`inveDetaillist` | API文件：`src/api/zijijin/index.js:242` | 来源组件：`src/views/fundPlat/InvestorInformation/index.vue`
- `DELETE /inveDetail/delete/${id}` | 接口名：`删除` | 函数：`inveDetaildelete` | API文件：`src/api/zijijin/index.js:426` | 来源组件：`src/views/fundPlat/InvestorInformation/index.vue`
- `GET /inveDetail/totalDetail/${fundId}` | 接口名：`列表合计` | 函数：`totalDetail` | API文件：`src/api/zijijin/index.js:775` | 来源组件：`src/views/fundPlat/InvestorInformation/index.vue`
- `GET /inveInfo/inveInfoList` | 接口名：`出资人信息列表` | 函数：`inveInfoList` | API文件：`src/api/ei-web/inveManage.js:4` | 来源组件：`src/views/fundPlat/InvestorInformation/index.vue`、`src/views/fundPlat/InvestorInformation/components/update.vue`、`src/views/fundPlat/InvestorInformation/components/updatedetail.vue`
- `POST /inveDetail/add` | 接口名：`新增` | 函数：`inveDetailadd` | API文件：`src/api/ei-web/projPart.js:1260` | 来源组件：`src/views/fundPlat/InvestorInformation/index.vue`、`src/views/fundPlat/InvestorInformation/components/update.vue`、`src/views/fundPlat/InvestorInformation/components/updatedetail.vue`
- `UNKNOWN inveDetail/detail/${id}` | 接口名：`获取详情` | 函数：`inveDetaildetail` | API文件：`src/api/ei-web/projPart.js:1714` | 来源组件：`src/views/fundPlat/InvestorInformation/components/update.vue`、`src/views/fundPlat/InvestorInformation/components/updatedetail.vue`
- `POST /surveyPlan/list` | 接口名：`项目尽调列表` | 函数：`list` | API文件：`src/api/ei-web/surveyPlan.js:3` | 来源组件：`src/api/ei-web/surveyPlan.js`
- `GET /surveyPlan/detail/${id}` | 接口名：`获取项目尽调详情` | 函数：`detail` | API文件：`src/api/ei-web/surveyPlan.js:11` | 来源组件：`src/api/ei-web/surveyPlan.js`
- `POST /surveyPlan/add` | 接口名：`项目尽调新增` | 函数：`add` | API文件：`src/api/ei-web/surveyPlan.js:18` | 来源组件：`src/api/ei-web/surveyPlan.js`
- `DELETE /surveyPlan/delete/${id}` | 接口名：`项目尽调删除` | 函数：`del` | API文件：`src/api/ei-web/surveyPlan.js:26` | 来源组件：`src/api/ei-web/surveyPlan.js`

### 基金走访
- 组件文件：`src/views/fundPlat/fundVisit/index.vue`, `src/views/fundPlat/fundVisit/components/update.vue`, `src/api/ei-web/common.js`, `src/api/ei-web/projPart.js`
- `POST /track/list` | 接口名：`基金走访` | 函数：`trackList` | API文件：`src/api/mujijin/index.js:324` | 来源组件：`src/views/fundPlat/fundVisit/index.vue`
- `DELETE /track/delete` | 接口名：`删除基金走访/项目跟踪接口` | 函数：`trackDel` | API文件：`src/api/mujijin/index.js:368` | 来源组件：`src/views/fundPlat/fundVisit/index.vue`
- `POST /track/add` | 接口名：`新增基金走访/项目跟踪、资源池走访` | 函数：`trackAdd` | API文件：`src/api/mujijin/index.js:341` | 来源组件：`src/views/fundPlat/fundVisit/components/update.vue`
- `POST /track/update` | 接口名：`修改基金走访/项目跟踪接口` | 函数：`trackUpdate` | API文件：`src/api/mujijin/index.js:350` | 来源组件：`src/views/fundPlat/fundVisit/components/update.vue`
- `GET /track/detail` | 接口名：`获取基金走访/项目跟踪接口详情` | 函数：`trackDetail` | API文件：`src/api/mujijin/index.js:359` | 来源组件：`src/views/fundPlat/fundVisit/components/update.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `GET /surveyPlan/member/${id}` | 接口名：`项目尽调列表` | 函数：`surveyPlanmember` | API文件：`src/api/ei-web/projPart.js:1133` | 来源组件：`src/api/ei-web/projPart.js`

### 基金立项
- 组件文件：`src/views/fundPlat/fundestablishment/index.vue`, `src/views/fundPlat/fundestablishment/components/update.vue`, `src/views/fundPlat/fundestablishment/components/updatedetail.vue`
- `POST /meetingDetail/fundAppList` | 接口名：`基金立项列表` | 函数：`meetingDetailfundAppList` | API文件：`src/api/zijijin/index.js:150` | 来源组件：`src/views/fundPlat/fundestablishment/index.vue`
- `GET /meetingDetail/fundMeetingDelete?detailId=${id}` | 接口名：`基金议案详情` | 函数：`meetingDetailfundMeetingDelete` | API文件：`src/api/zijijin/index.js:384` | 来源组件：`src/views/fundPlat/fundestablishment/index.vue`
- `GET /meetingDetail/fundMeetingDetail?detailId=${detailId}&inveId=${inveId||''}` | 接口名：`基金立项详情/预审会、投决会` | 函数：`meetingDetailfundMeetingDetail` | API文件：`src/api/ei-web/projPart.js:105` | 来源组件：`src/views/fundPlat/fundestablishment/index.vue`、`src/views/fundPlat/fundestablishment/components/update.vue`、`src/views/fundPlat/fundestablishment/components/updatedetail.vue`
- `GET /result/detailInfo` | 接口名：`获取会议管理-会议结果-会议结果录入详情` | 函数：`resultDetail` | API文件：`src/api/ei-web/projPart.js:244` | 来源组件：`src/views/fundPlat/fundestablishment/index.vue`
- `POST meetingDetail/addFundApp` | 接口名：`新增基金立项` | 函数：`meetingDetailaddFundApp` | API文件：`src/api/ei-web/projPart.js:1188` | 来源组件：`src/views/fundPlat/fundestablishment/components/update.vue`、`src/views/fundPlat/fundestablishment/components/updatedetail.vue`
- `GET meetingDetail/generateName?businessId=${projId}&meetingType=${meetingType}` | 接口名：`会议案名称获取接口` | 函数：`meetingDetailgenerateName` | API文件：`src/api/ei-web/projPart.js:58` | 来源组件：`src/views/fundPlat/fundestablishment/components/updatedetail.vue`
- `POST /backUp/saveBaseInfo` | 接口名：`基本信息保存接口` | 函数：`backUpsaveBaseInfo` | API文件：`src/api/ei-web/projPart.js:78` | 来源组件：`src/views/fundPlat/fundestablishment/components/updatedetail.vue`
- `GET /backUp/getBaseInfo?businessId=${businessId}&businessType=${businessType}` | 接口名：`返回基本信息` | 函数：`backUpgetBaseInfo` | API文件：`src/api/ei-web/projPart.js:93` | 来源组件：`src/views/fundPlat/fundestablishment/components/updatedetail.vue`

### 基金尽调
- 组件文件：`src/views/fundPlat/fundInvestigate/index.vue`, `src/views/fundPlat/fundInvestigate/form.vue`
- `POST /surveyPlan/list` | 接口名：`项目尽调列表` | 函数：`list` | API文件：`src/api/ei-web/surveyPlan.js:3` | 来源组件：`src/views/fundPlat/fundInvestigate/index.vue`
- `POST /surveyPlan/add` | 接口名：`项目尽调新增` | 函数：`add` | API文件：`src/api/ei-web/surveyPlan.js:18` | 来源组件：`src/views/fundPlat/fundInvestigate/index.vue`
- `DELETE /surveyPlan/delete/${id}` | 接口名：`项目尽调删除` | 函数：`del` | API文件：`src/api/ei-web/surveyPlan.js:26` | 来源组件：`src/views/fundPlat/fundInvestigate/index.vue`
- `GET /surveyPlan/detail/${id}` | 接口名：`获取项目尽调详情` | 函数：`detail` | API文件：`src/api/ei-web/surveyPlan.js:11` | 来源组件：`src/views/fundPlat/fundInvestigate/form.vue`

### 所属企业预审会
- 组件文件：`src/views/fundPlat/fundInveMeeting/index.vue`, `src/views/fundPlat/fundInveMeeting/components/update.vue`, `src/views/fundPlat/fundInveMeeting/components/updatedetail.vue`, `src/views/fundPlat/fundInveMeeting/components/feedback.vue`, `src/api/ei-web/fundDetail.js`, `src/api/ei-web/projPart.js`
- `POST /meetingDetail/addFundInvestmentMeeting` | 接口名：`基金投委会` | 函数：`addFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:65` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /meetingDetail/pageFundInvestmentMeeting` | 接口名：`基金投委会分页` | 函数：`pageFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:73` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /meetingDetail/detailFundInvestmentMeeting` | 接口名：`基金投委会详情` | 函数：`detailFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:81` | 来源组件：`src/api/ei-web/fundDetail.js`
- `DELETE /meetingDetail/deleteFundInvestmentMeeting` | 接口名：`删除基金投委会` | 函数：`deleteFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:89` | 来源组件：`src/api/ei-web/fundDetail.js`
- `POST /meetingDetail/addPartyMeeting` | 接口名：`保存党委会` | 函数：`addCpMeeting` | API文件：`src/api/ei-web/projPart.js:1037` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /meetingDetail/partyMeetingPage` | 接口名：`党委会分页` | 函数：`partyMeetinglist` | API文件：`src/api/ei-web/projPart.js:1061` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /meetingDetail/detailPartyMeetResolution?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}` | 接口名：`党委会详情` | 函数：`detailPartyMeetResolution` | API文件：`src/api/ei-web/projPart.js:1084` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/addPreMeeting` | 接口名：`保存预审会` | 函数：`meetingDetailaddPreMeeting` | API文件：`src/api/ei-web/projPart.js:1112` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/preMeetinglist` | 接口名：`预审会列表` | 函数：`meetingDetailpreMeetinglist` | API文件：`src/api/ei-web/projPart.js:1399` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /meetingDetail/deletePreMeeting/${id}` | 接口名：`删除预审会议` | 函数：`meetingDetaildeletePreMeeting` | API文件：`src/api/ei-web/projPart.js:1406` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/fundInveMeeting/index.vue`
- `GET /meetingDetail/fundMeetingDelete?detailId=${id}` | 接口名：`基金议案详情` | 函数：`meetingDetailfundMeetingDelete` | API文件：`src/api/zijijin/index.js:384` | 来源组件：`src/views/fundPlat/fundInveMeeting/index.vue`
- `GET /backUp/getBaseInfo?businessId=${businessId}&businessType=${businessType}` | 接口名：`返回基本信息` | 函数：`backUpgetBaseInfo` | API文件：`src/api/ei-web/projPart.js:93` | 来源组件：`src/views/fundPlat/fundInveMeeting/index.vue`、`src/views/fundPlat/fundInveMeeting/components/update.vue`、`src/views/fundPlat/fundInveMeeting/components/updatedetail.vue`、`src/views/fundPlat/fundInveMeeting/components/feedback.vue`
- `GET /meetingDetail/fundMeetingDetail?detailId=${detailId}&inveId=${inveId||''}` | 接口名：`基金立项详情/预审会、投决会` | 函数：`meetingDetailfundMeetingDetail` | API文件：`src/api/ei-web/projPart.js:105` | 来源组件：`src/views/fundPlat/fundInveMeeting/index.vue`、`src/views/fundPlat/fundInveMeeting/components/update.vue`、`src/views/fundPlat/fundInveMeeting/components/updatedetail.vue`
- `GET /result/detailInfo` | 接口名：`获取会议管理-会议结果-会议结果录入详情` | 函数：`resultDetail` | API文件：`src/api/ei-web/projPart.js:244` | 来源组件：`src/views/fundPlat/fundInveMeeting/index.vue`
- `POST /inveDetail/list` | 接口名：`列表` | 函数：`inveDetaillist` | API文件：`src/api/zijijin/index.js:242` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/update.vue`、`src/views/fundPlat/fundInveMeeting/components/updatedetail.vue`
- `POST /backUp/saveBaseInfo` | 接口名：`基本信息保存接口` | 函数：`backUpsaveBaseInfo` | API文件：`src/api/ei-web/projPart.js:78` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/update.vue`
- `GET /meetingDetail/initMeetingDetail` | 接口名：`基金预审会的最新审核的数据` | 函数：`initMeetingDetail` | API文件：`src/api/ei-web/projPart.js:117` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/update.vue`
- `GET /meetingDetail/getDeptManager` | 接口名：`获取当前登录人的部门总监` | 函数：`meetingDetailgetDeptManager` | API文件：`src/api/ei-web/projPart.js:1146` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/update.vue`
- `POST /meetingDetail/addFundMeeting` | 接口名：`基金保存预审会` | 函数：`meetingDetailaddFundMeeting` | API文件：`src/api/ei-web/projPart.js:1153` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/update.vue`
- `GET /fundInfo/detail?fundId=${id}` | 接口名：`获取基金信息详情` | 函数：`fundInfoDetail` | API文件：`src/api/mujijin/index.js:87` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/updatedetail.vue`
- `GET meetingDetail/generateName?businessId=${projId}&meetingType=${meetingType}` | 接口名：`会议案名称获取接口` | 函数：`meetingDetailgenerateName` | API文件：`src/api/ei-web/projPart.js:58` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/updatedetail.vue`
- `GET /investMeeting/detail/?detailId=${detailId}&meetingId=${meetingId}` | 接口名：`会议管理获取详情` | 函数：`investMeetingdetail` | API文件：`src/api/ei-web/projPart.js:192` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/updatedetail.vue`、`src/views/fundPlat/fundInveMeeting/components/feedback.vue`
- `GET /meetingDetail/riskDeatil?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}&inveId=${inveId}` | 接口名：`获取议案价值与风险判断表详情` | 函数：`meetingDetailriskDeatil` | API文件：`src/api/ei-web/projPart.js:157` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/feedback.vue`
- `GET /meetingDetail/financeDeatil?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}&inveId=${inveId}` | 接口名：`获取财务信息` | 函数：`meetingDetailfinanceDeatil` | API文件：`src/api/ei-web/projPart.js:169` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/feedback.vue`
- `GET /meetingDetail/termsDeatil?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}&inveId=${inveId}` | 接口名：`获取拟定主要条款信息` | 函数：`meetingDetailtermsDeatil` | API文件：`src/api/ei-web/projPart.js:175` | 来源组件：`src/views/fundPlat/fundInveMeeting/components/feedback.vue`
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
- `GET /meetingDetail/fundMeetingDelete?detailId=${id}` | 接口名：`基金议案详情` | 函数：`meetingDetailfundMeetingDelete` | API文件：`src/api/zijijin/index.js:384` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`
- `GET /backUp/getBaseInfo?businessId=${businessId}&businessType=${businessType}` | 接口名：`返回基本信息` | 函数：`backUpgetBaseInfo` | API文件：`src/api/ei-web/projPart.js:93` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `GET /meetingDetail/fundMeetingDetail?detailId=${detailId}&inveId=${inveId||''}` | 接口名：`基金立项详情/预审会、投决会` | 函数：`meetingDetailfundMeetingDetail` | API文件：`src/api/ei-web/projPart.js:105` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `GET /investMeeting/detail/?detailId=${detailId}&meetingId=${meetingId}` | 接口名：`会议管理获取详情` | 函数：`investMeetingdetail` | API文件：`src/api/ei-web/projPart.js:192` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `POST /inveDetail/list` | 接口名：`列表` | 函数：`inveDetaillist` | API文件：`src/api/zijijin/index.js:242` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `GET /meetingDetail/initMeetingDetail` | 接口名：`基金预审会的最新审核的数据` | 函数：`initMeetingDetail` | API文件：`src/api/ei-web/projPart.js:117` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`
- `GET /meetingDetail/getDeptManager` | 接口名：`获取当前登录人的部门总监` | 函数：`meetingDetailgetDeptManager` | API文件：`src/api/ei-web/projPart.js:1146` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`
- `POST /meetingDetail/addFundDecisionMeeting` | 接口名：`基金保存投决会` | 函数：`addFundDecisionMeeting` | API文件：`src/api/ei-web/projPart.js:1174` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`
- `GET /fundInfo/detail?fundId=${id}` | 接口名：`获取基金信息详情` | 函数：`fundInfoDetail` | API文件：`src/api/mujijin/index.js:87` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `GET meetingDetail/generateName?businessId=${projId}&meetingType=${meetingType}` | 接口名：`会议案名称获取接口` | 函数：`meetingDetailgenerateName` | API文件：`src/api/ei-web/projPart.js:58` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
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
- `GET /meetingDetail/fundMeetingDelete?detailId=${id}` | 接口名：`基金议案详情` | 函数：`meetingDetailfundMeetingDelete` | API文件：`src/api/zijijin/index.js:384` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`
- `GET /backUp/getBaseInfo?businessId=${businessId}&businessType=${businessType}` | 接口名：`返回基本信息` | 函数：`backUpgetBaseInfo` | API文件：`src/api/ei-web/projPart.js:93` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `GET /meetingDetail/fundMeetingDetail?detailId=${detailId}&inveId=${inveId||''}` | 接口名：`基金立项详情/预审会、投决会` | 函数：`meetingDetailfundMeetingDetail` | API文件：`src/api/ei-web/projPart.js:105` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `GET /investMeeting/detail/?detailId=${detailId}&meetingId=${meetingId}` | 接口名：`会议管理获取详情` | 函数：`investMeetingdetail` | API文件：`src/api/ei-web/projPart.js:192` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/index.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `POST /inveDetail/list` | 接口名：`列表` | 函数：`inveDetaillist` | API文件：`src/api/zijijin/index.js:242` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`、`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `GET /meetingDetail/initMeetingDetail` | 接口名：`基金预审会的最新审核的数据` | 函数：`initMeetingDetail` | API文件：`src/api/ei-web/projPart.js:117` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`
- `GET /meetingDetail/getDeptManager` | 接口名：`获取当前登录人的部门总监` | 函数：`meetingDetailgetDeptManager` | API文件：`src/api/ei-web/projPart.js:1146` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`
- `POST /meetingDetail/addFundDecisionMeeting` | 接口名：`基金保存投决会` | 函数：`addFundDecisionMeeting` | API文件：`src/api/ei-web/projPart.js:1174` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/update.vue`
- `GET /fundInfo/detail?fundId=${id}` | 接口名：`获取基金信息详情` | 函数：`fundInfoDetail` | API文件：`src/api/mujijin/index.js:87` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
- `GET meetingDetail/generateName?businessId=${projId}&meetingType=${meetingType}` | 接口名：`会议案名称获取接口` | 函数：`meetingDetailgenerateName` | API文件：`src/api/ei-web/projPart.js:58` | 来源组件：`src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue`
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
- `GET /performance/detail/${id}` | 接口名：`获取基金业绩详情` | 函数：`performanceDetail` | API文件：`src/api/ei-web/fundDetail.js:339` | 来源组件：`src/api/ei-web/fundDetail.js`
- `DELETE /performance/delete/${id}` | 接口名：`删除基金业绩` | 函数：`performanceDelete` | API文件：`src/api/ei-web/fundDetail.js:346` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /performance/init/?fundId=${params.id}&baseDate=${params.baseDate}` | 接口名：`获取基金业绩回收金额和投资金额` | 函数：`performanceInit` | API文件：`src/api/ei-web/fundDetail.js:353` | 来源组件：`src/api/ei-web/fundDetail.js`
- `POST /performance/chart` | 接口名：`基金业绩图表` | 函数：`performanceChart` | API文件：`src/api/ei-web/fundDetail.js:360` | 来源组件：`src/api/ei-web/fundDetail.js`

### 决策备案
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`, `src/views/fundPlat/fundAssetsRecord/index.vue`, `src/views/fundPlat/fundAssetsRecord/components/form.vue`, `src/api/ei-web/common.js`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /assetsRecord/list` | 接口名：`列表市国资委备案` | 函数：`assetsRecordList` | API文件：`src/api/ei-web/businessView.js:736` | 来源组件：`src/views/fundPlat/fundAssetsRecord/index.vue`
- `DELETE /assetsRecord/delete/${id}` | 接口名：`删除` | 函数：`assetsRecordDelete` | API文件：`src/api/ei-web/businessView.js:759` | 来源组件：`src/views/fundPlat/fundAssetsRecord/index.vue`
- `GET /assetsRecord/detail/${id}` | 接口名：`获取详情` | 函数：`assetsRecordDetail` | API文件：`src/api/ei-web/businessView.js:744` | 来源组件：`src/views/fundPlat/fundAssetsRecord/components/form.vue`
- `POST /assetsRecord/save` | 接口名：`保存` | 函数：`assetsRecordSave` | API文件：`src/api/ei-web/businessView.js:751` | 来源组件：`src/views/fundPlat/fundAssetsRecord/components/form.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 基金投决会
- 组件文件：`src/views/fundPlat/mujijin/component/View.vue`, `src/views/fundPlat/mujijin/component/Modify.vue`, `src/views/fundPlat/mujijin/component/addFund/Select.vue`, `src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`, `src/api/ei-web/fundDetail.js`, `src/api/mujijin/index.js`
- `POST /meetingDetail/addInveMeeting` | 接口名：`保存投委会` | 函数：`meetingDetailaddInveMeeting` | API文件：`src/api/ei-web/projPart.js:1281` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/inveMeetinglist` | 接口名：`投委会列表` | 函数：`meetingDetailinveMeetinglist` | API文件：`src/api/zijijin/index.js:249` | 来源组件：`src/api/zijijin/index.js`
- `GET /invcom/list?fundId=${fundId}` | 接口名：`基金投委会表列表` | 函数：`fundDetailInnerList` | API文件：`src/api/ei-web/fundDetail.js:12` | 来源组件：`src/api/ei-web/fundDetail.js`
- `DELETE /fundinvcom/delete/${ids.ids}` | 接口名：`删除内部机构` | 函数：`deleteFundIncom` | API文件：`src/api/ei-web/fundDetail.js:20` | 来源组件：`src/api/ei-web/fundDetail.js`
- `POST /invcom/add` | 接口名：`新增基金投委会表` | 函数：`invcomadd` | API文件：`src/api/ei-web/projPart.js:1267` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /invcom/updatePerson` | 接口名：`更新内部机构人员接口` | 函数：`invcomupdatePerson` | API文件：`src/api/ei-web/projPart.js:1274` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /invcom/getPerson/${id}` | 接口名：`投委会人员` | 函数：`invcomgetPerson` | API文件：`src/api/ei-web/projPart.js:1719` | 来源组件：`src/api/ei-web/projPart.js`
- `DELETE /fundinvcom/deletePerson/${id}` | 接口名：`删除基金投委会人员` | 函数：`fundinvcomdeletePerson` | API文件：`src/api/ei-web/projPart.js:1725` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /track/list` | 接口名：`基金走访` | 函数：`trackList` | API文件：`src/api/mujijin/index.js:324` | 来源组件：`src/api/mujijin/index.js`
- `POST /track/synergyProjList` | 接口名：`项目跟踪` | 函数：`trackProjList` | API文件：`src/api/mujijin/index.js:332` | 来源组件：`src/api/mujijin/index.js`
- `POST /track/add` | 接口名：`新增基金走访/项目跟踪、资源池走访` | 函数：`trackAdd` | API文件：`src/api/mujijin/index.js:341` | 来源组件：`src/api/mujijin/index.js`
- `POST /track/update` | 接口名：`修改基金走访/项目跟踪接口` | 函数：`trackUpdate` | API文件：`src/api/mujijin/index.js:350` | 来源组件：`src/api/mujijin/index.js`
- `GET /track/detail` | 接口名：`获取基金走访/项目跟踪接口详情` | 函数：`trackDetail` | API文件：`src/api/mujijin/index.js:359` | 来源组件：`src/api/mujijin/index.js`
- `DELETE /track/delete` | 接口名：`删除基金走访/项目跟踪接口` | 函数：`trackDel` | API文件：`src/api/mujijin/index.js:368` | 来源组件：`src/api/mujijin/index.js`

### 协议签订
- 组件文件：`src/views/fundPlat/mujijin/investmentAgreement/index.vue`, `src/views/fundPlat/mujijin/investmentAgreement/components/update.vue`, `src/views/fundPlat/mujijin/investmentAgreement/components/restockModal.vue`, `src/views/fundPlat/mujijin/investmentAgreement/components/hostoryList.vue`, `src/views/fundPlat/mujijin/investmentAgreement/components/updateCopy.vue`, `src/api/ei-web/common.js`
- `GET /contractFile/listAggree` | 接口名：`投资协议数据表列表` | 函数：`contractFilelistAggree` | API文件：`src/api/ei-web/projPart.js:823` | 来源组件：`src/views/fundPlat/mujijin/investmentAgreement/index.vue`、`src/views/fundPlat/mujijin/investmentAgreement/components/restockModal.vue`
- `DELETE /contractFile/deleteAggree/${id}` | 接口名：`删除投资协议数据表` | 函数：`contractFiledeleteAggree` | API文件：`src/api/ei-web/projPart.js:845` | 来源组件：`src/views/fundPlat/mujijin/investmentAgreement/index.vue`
- `GET /contractFile/detail/${id}` | 接口名：`获取项目合同文件信息详情` | 函数：`contractFiledetail` | API文件：`src/api/ei-web/projPart.js:858` | 来源组件：`src/views/fundPlat/mujijin/investmentAgreement/index.vue`、`src/views/fundPlat/mujijin/investmentAgreement/components/update.vue`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`getfundInfo` | API文件：`src/api/ei-web/resourcePool.js:43` | 来源组件：`src/views/fundPlat/mujijin/investmentAgreement/index.vue`
- `GET /contractFile/getCode` | 接口名：`获取协议编码` | 函数：`contractFilegetCode` | API文件：`src/api/ei-web/projPart.js:888` | 来源组件：`src/views/fundPlat/mujijin/investmentAgreement/components/update.vue`
- `POST /contractFile/addFundAggree` | 接口名：`基金新增投资协议` | 函数：`addFundAggree` | API文件：`src/api/ei-web/projPart.js:903` | 来源组件：`src/views/fundPlat/mujijin/investmentAgreement/components/update.vue`
- `POST /contractFile/addAggree` | 接口名：`新增投资协议` | 函数：`addAggree` | API文件：`src/api/ei-web/projPart.js:896` | 来源组件：`src/views/fundPlat/mujijin/investmentAgreement/components/updateCopy.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 基金出资
- 组件文件：`src/views/fundPlat/Contributions/index.vue`, `src/views/fundPlat/Contributions/components/update.vue`, `src/views/fundPlat/Contributions/components/updatedetail.vue`, `src/views/fundPlat/Contributions/components/Select.vue`
- `POST /payment/listFund` | 接口名：`基金投资支付列表` | 函数：`paymentlistFund` | API文件：`src/api/zijijin/index.js:183` | 来源组件：`src/views/fundPlat/Contributions/index.vue`
- `DELETE /payment/delete/${id}` | 接口名：`删除投资支付表（四合一）` | 函数：`paymentdelete` | API文件：`src/api/zijijin/index.js:390` | 来源组件：`src/views/fundPlat/Contributions/index.vue`
- `GET payment/detailFund/${id}` | 接口名：`基金/项目投资支付详情` | 函数：`paymentdetailFund` | API文件：`src/api/ei-web/projPart.js:99` | 来源组件：`src/views/fundPlat/Contributions/index.vue`、`src/views/fundPlat/Contributions/components/update.vue`、`src/views/fundPlat/Contributions/components/updatedetail.vue`
- `GET payment/contractInitDetail` | 接口名：`新增基金详情-出资初始化数据` | 函数：`contractInitDetail` | API文件：`src/api/ei-web/projPart.js:1209` | 来源组件：`src/views/fundPlat/Contributions/index.vue`、`src/views/fundPlat/Contributions/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/Contributions/index.vue`、`src/views/fundPlat/Contributions/components/update.vue`
- `POST /inveDetail/list` | 接口名：`列表` | 函数：`inveDetaillist` | API文件：`src/api/zijijin/index.js:242` | 来源组件：`src/views/fundPlat/Contributions/components/update.vue`、`src/views/fundPlat/Contributions/components/updatedetail.vue`
- `POST payment/addFund` | 接口名：`投资支付新增` | 函数：`paymentaddFund` | API文件：`src/api/ei-web/projPart.js:1195` | 来源组件：`src/views/fundPlat/Contributions/components/update.vue`、`src/views/fundPlat/Contributions/components/updatedetail.vue`
- `POST /fundMcInfoList` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/ei-web/McInfo.js:20` | 来源组件：`src/views/fundPlat/Contributions/components/update.vue`、`src/views/fundPlat/Contributions/components/updatedetail.vue`
- `GET /fundInfo/detail?fundId=${id}` | 接口名：`获取基金信息详情` | 函数：`fundInfoDetail` | API文件：`src/api/mujijin/index.js:87` | 来源组件：`src/views/fundPlat/Contributions/components/update.vue`

### 基金业绩
- 组件文件：`src/views/fundPlat/fundPerformance/components/lineBar2.vue`, `src/views/fundPlat/fundPerformance1/components/lineBar2.vue`, `src/views/fundPlat/fundPerformance/index.vue`, `src/views/fundPlat/fundPerformance1/index.vue`, `src/views/fundPlat/fundPerformance/components/update.vue`, `src/views/fundPlat/fundPerformance1/components/update.vue`, `src/api/jincai/fundPlat/apiServer.js`
- `POST /performance/chart` | 接口名：`基金业绩图表` | 函数：`performanceChart` | API文件：`src/api/ei-web/fundDetail.js:360` | 来源组件：`src/views/fundPlat/fundPerformance/components/lineBar2.vue`、`src/views/fundPlat/fundPerformance1/components/lineBar2.vue`
- `POST /performance/list` | 接口名：`基金业绩列表` | 函数：`performanceList` | API文件：`src/api/ei-web/fundDetail.js:323` | 来源组件：`src/views/fundPlat/fundPerformance/index.vue`、`src/views/fundPlat/fundPerformance1/index.vue`
- `DELETE /performance/delete/${id}` | 接口名：`删除基金业绩` | 函数：`performanceDelete` | API文件：`src/api/ei-web/fundDetail.js:346` | 来源组件：`src/views/fundPlat/fundPerformance/index.vue`、`src/views/fundPlat/fundPerformance1/index.vue`
- `POST /proj/list` | 接口名：`项目列表` | 函数：`projList` | API文件：`src/api/project/index.js:4` | 来源组件：`src/views/fundPlat/fundPerformance/index.vue`、`src/views/fundPlat/fundPerformance1/index.vue`
- `POST /performance/add` | 接口名：`新增基金业绩` | 函数：`performanceAdd` | API文件：`src/api/ei-web/fundDetail.js:331` | 来源组件：`src/views/fundPlat/fundPerformance/components/update.vue`、`src/views/fundPlat/fundPerformance1/components/update.vue`
- `GET /performance/detail/${id}` | 接口名：`获取基金业绩详情` | 函数：`performanceDetail` | API文件：`src/api/ei-web/fundDetail.js:339` | 来源组件：`src/views/fundPlat/fundPerformance/components/update.vue`、`src/views/fundPlat/fundPerformance1/components/update.vue`
- `GET /performance/init/?fundId=${params.id}&baseDate=${params.baseDate}` | 接口名：`获取基金业绩回收金额和投资金额` | 函数：`performanceInit` | API文件：`src/api/ei-web/fundDetail.js:353` | 来源组件：`src/views/fundPlat/fundPerformance/components/update.vue`、`src/views/fundPlat/fundPerformance1/components/update.vue`
- `GET ${api.urlApi}selectFpThreemeetingInfo?pageSize=${params.pageSize ? params.pageSize : 10
      }&currPage=${params.currPage ? params.currPage : 1}&projId=${params.projId
      }&inveId=${params.inveId}&carrier=${params.carrier}&importantType=${params.importantType
      }` | 接口名：`投基金，投项目--投后事项--分页查询` | 函数：`selectFpThreemeetingInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:602` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST ${api.urlApi}addFpThreemeetingInfo` | 接口名：`投基金，投项目--投后事项--新增` | 函数：`addFpThreemeetingInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:613` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST ${api.urlApi}updateFpThreemeetingInfo` | 接口名：`投基金，投项目--投后事项--修改` | 函数：`updateFpThreemeetingInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:621` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST ${api.urlApi}deleteFpThreemeetingInfo?pkId=${params.pkId}` | 接口名：`投基金，投项目--投后事项--删除` | 函数：`deleteFpThreemeetingInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:629` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`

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
- `DELETE /contractOther/delete/${id}` | 接口名：`删除协议关键条款` | 函数：`contractOtherDel` | API文件：`src/api/ei-web/inveSituation.js:38` | 来源组件：`src/api/ei-web/inveSituation.js`
- `GET /contractOther/detail/${id}` | 接口名：`获取详情` | 函数：`contractOtherDetail` | API文件：`src/api/ei-web/inveSituation.js:44` | 来源组件：`src/api/ei-web/inveSituation.js`
- `POST /contractOther/check` | 接口名：`检查出资人是否存在` | 函数：`contractOtherCheck` | API文件：`src/api/ei-web/inveSituation.js:51` | 来源组件：`src/api/ei-web/inveSituation.js`

### 招商引资
- 组件文件：`src/views/fundPlat/attractInvestment/index.vue`, `src/views/fundPlat/attract/index.vue`
- `GET /proj/attractOverview` | 接口名：`招商引资数据概览` | 函数：`attractOverview` | API文件：`src/api/mujijin/index.js:390` | 来源组件：`src/views/fundPlat/attractInvestment/index.vue`
- `POST /proj/attractProjInFundList` | 接口名：`基金里招商引资项目列表` | 函数：`attractProjInFundList` | API文件：`src/api/mujijin/index.js:397` | 来源组件：`src/views/fundPlat/attractInvestment/index.vue`
- `POST /person/list` | 接口名：`人才引进数据表列表` | 函数：`personList` | API文件：`src/api/ei-web/reinvestment.js:75` | 来源组件：`src/views/fundPlat/attract/index.vue`
- `POST /person/add` | 接口名：`新增人才引进数据表` | 函数：`personAdd` | API文件：`src/api/ei-web/reinvestment.js:82` | 来源组件：`src/views/fundPlat/attract/index.vue`
- `DELETE /person/delete/${id}` | 接口名：`删除人才引进数据表` | 函数：`personDel` | API文件：`src/api/ei-web/reinvestment.js:89` | 来源组件：`src/views/fundPlat/attract/index.vue`
- `POST /proj/outerList` | 接口名：`外部项目列表` | 函数：`outerList` | API文件：`src/api/ei-web/externalProj.js:201` | 来源组件：`src/views/fundPlat/attract/index.vue`

### 返投项目
- 组件文件：`src/views/fundPlat/reinvestProj/index.vue`, `src/api/ei-web/fundDetail.js`
- `POST /backfill/lastSuccessDetail` | 接口名：`基金最近一条审核成功的返投认定详情列表` | 函数：`lastSuccessDetail` | API文件：`src/api/mujijin/index.js:404` | 来源组件：`src/views/fundPlat/reinvestProj/index.vue`
- `POST /backfill/lastSuccessOverview` | 接口名：`基金最近一条审核成功的返投认定数据预览` | 函数：`lastSuccessOverview` | API文件：`src/api/mujijin/index.js:411` | 来源组件：`src/views/fundPlat/reinvestProj/index.vue`
- `GET fundAnalysisReportList` | 接口名：`基金定期报告列表` | 函数：`fundAnalysisReportList` | API文件：`src/api/ei-web/fundDetail.js:161` | 来源组件：`src/api/ei-web/fundDetail.js`

### 我方定期估值
- 未在对应组件文件中识别到直接 import 的 `@/api` 接口。

### 委派人员管理
- 组件文件：`src/views/fundPlat/personnelAssignment/index.vue`, `src/views/fundPlat/personnelAssignment/components/update.vue`, `src/api/ei-web/perform.js`, `src/api/ei-web/personnelAssignment.js`, `src/api/eid-web/request.js`, `src/api/jincai/apiServer.js`
- `GET /dispatchReport/list` | 接口名：`人员委派数据表列表` | 函数：`dispatchReportList` | API文件：`src/api/ei-web/perform.js:3` | 来源组件：`src/api/ei-web/perform.js`
- `POST /dispatchReport/add` | 接口名：`新增人员委派数据表` | 函数：`dispatchReportAdd` | API文件：`src/api/ei-web/perform.js:11` | 来源组件：`src/api/ei-web/perform.js`
- `GET /dispatchReport/detail/${id}` | 接口名：`获取人员委派数据表详情` | 函数：`dispatchReportDetail` | API文件：`src/api/ei-web/perform.js:27` | 来源组件：`src/api/ei-web/perform.js`
- `DELETE /dispatchReport/delete/${id}` | 接口名：`删除人员委派数据表` | 函数：`dispatchReportDelete` | API文件：`src/api/ei-web/perform.js:34` | 来源组件：`src/api/ei-web/perform.js`
- `GET /dispatch/selectEntByDispatchUserId` | 接口名：`根据派遣用户ID查询企业` | 函数：`selectEntByDispatchUserId` | API文件：`src/api/ei-web/perform.js:41` | 来源组件：`src/api/ei-web/perform.js`
- `GET /dispatch/selectPostByEntId` | 接口名：`根据派遣人员和企业ID获取岗位信息` | 函数：`selectPostByEntId` | API文件：`src/api/ei-web/perform.js:49` | 来源组件：`src/api/ei-web/perform.js`
- `GET /dispatch/selectDispatchYearByPostType` | 接口名：`根据人员、企业、岗位获取派遣年度信息` | 函数：`selectDispatchYearByPostType` | API文件：`src/api/ei-web/perform.js:57` | 来源组件：`src/api/ei-web/perform.js`
- `GET /dispatch/selectDispatchSessionByYear` | 接口名：`根据人员、企业、岗位、年度获取界数信息` | 函数：`selectDispatchSessionByYear` | API文件：`src/api/ei-web/perform.js:65` | 来源组件：`src/api/ei-web/perform.js`
- `POST /dispatch/add` | 接口名：`新增人员委派数据表` | 函数：`dispatchAdd` | API文件：`src/api/ei-web/personnelAssignment.js:4` | 来源组件：`src/api/ei-web/personnelAssignment.js`、`src/views/fundPlat/personnelAssignment/components/update.vue`
- `POST /dispatch/update` | 接口名：`修改人员委派数据表` | 函数：`dispatchUpdate` | API文件：`src/api/ei-web/personnelAssignment.js:13` | 来源组件：`src/api/ei-web/personnelAssignment.js`
- `DELETE /dispatch/delete/${id}` | 接口名：`删除人员委派数据表` | 函数：`dispatchDelete` | API文件：`src/api/ei-web/personnelAssignment.js:21` | 来源组件：`src/api/ei-web/personnelAssignment.js`、`src/views/fundPlat/personnelAssignment/index.vue`
- `GET /dispatch/list` | 接口名：`人员委派数据表列表` | 函数：`dispatchList` | API文件：`src/api/ei-web/personnelAssignment.js:28` | 来源组件：`src/api/ei-web/personnelAssignment.js`、`src/views/fundPlat/personnelAssignment/index.vue`
- `GET /dispatch/detail/${id}` | 接口名：`获取人员委派数据表详情` | 函数：`dispatchDetail` | API文件：`src/api/ei-web/personnelAssignment.js:36` | 来源组件：`src/api/ei-web/personnelAssignment.js`、`src/views/fundPlat/personnelAssignment/index.vue`、`src/views/fundPlat/personnelAssignment/components/update.vue`
- `GET /report/getReportList` | 接口名：`基金定期报告列表` | 函数：`getReportList` | API文件：`src/api/eid-web/request.js:362` | 来源组件：`src/api/eid-web/request.js`
- `POST /fundAnalysisReport/save` | 接口名：`基金分析报告新增` | 函数：`fundAnalysisReportSave` | API文件：`src/api/eid-web/request.js:370` | 来源组件：`src/api/eid-web/request.js`
- `GET /getReportDetail/${params.id}` | 接口名：`基金分析报告详细信息` | 函数：`getReportDetail` | API文件：`src/api/eid-web/request.js:378` | 来源组件：`src/api/eid-web/request.js`
- `GET /fundAnalysisReport/delete/${params.id}` | 接口名：`删除` | 函数：`fundAnalysisReportDel` | API文件：`src/api/eid-web/request.js:386` | 来源组件：`src/api/eid-web/request.js`
- `POST ${api.urlApi}fundAnalysisReport/update/${params.rptId}` | 接口名：`基金分析报告修改` | 函数：`fundAnalysisReportUpdate` | API文件：`src/api/jincai/apiServer.js:70` | 来源组件：`src/api/jincai/apiServer.js`
- `POST ${api.urlApi}fundAnalysisReport/add` | 接口名：`基金分析报告新增` | 函数：`fundAnalysisReport` | API文件：`src/api/jincai/apiServer.js:476` | 来源组件：`src/api/jincai/apiServer.js`
- `POST /fundMcInfoList` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/ei-web/McInfo.js:20` | 来源组件：`src/views/fundPlat/personnelAssignment/index.vue`
- `POST /fundInfo/allFundList` | 接口名：`基金信息列表` | 函数：`allFundList` | API文件：`src/api/mujijin/index.js:21` | 来源组件：`src/views/fundPlat/personnelAssignment/components/update.vue`

### 协议执行情况
- 组件文件：`src/views/fundPlat/inveSituation/index.vue`, `src/views/fundPlat/inveSituation/voteForm.vue`
- `GET /contractOther/list` | 接口名：`协议关键条款及协议执行情况列表` | 函数：`contractOtherList` | API文件：`src/api/ei-web/inveSituation.js:4` | 来源组件：`src/views/fundPlat/inveSituation/index.vue`
- `POST /contractOther/add` | 接口名：`新增协议关键条款及协议执行情况` | 函数：`contractOtherAdd` | API文件：`src/api/ei-web/inveSituation.js:21` | 来源组件：`src/views/fundPlat/inveSituation/index.vue`
- `DELETE /contractOther/delete/${id}` | 接口名：`删除协议关键条款` | 函数：`contractOtherDel` | API文件：`src/api/ei-web/inveSituation.js:38` | 来源组件：`src/views/fundPlat/inveSituation/index.vue`
- `GET /contractOther/detail/${id}` | 接口名：`获取详情` | 函数：`contractOtherDetail` | API文件：`src/api/ei-web/inveSituation.js:44` | 来源组件：`src/views/fundPlat/inveSituation/voteForm.vue`
- `POST /contractOther/check` | 接口名：`检查出资人是否存在` | 函数：`contractOtherCheck` | API文件：`src/api/ei-web/inveSituation.js:51` | 来源组件：`src/views/fundPlat/inveSituation/voteForm.vue`
- `GET /contractFile/listAggree` | 接口名：`投资协议数据表列表` | 函数：`contractFilelistAggree` | API文件：`src/api/ei-web/projPart.js:823` | 来源组件：`src/views/fundPlat/inveSituation/voteForm.vue`
- `GET /contractFile/detail/${id}` | 接口名：`获取项目合同文件信息详情` | 函数：`contractFiledetail` | API文件：`src/api/ei-web/projPart.js:858` | 来源组件：`src/views/fundPlat/inveSituation/voteForm.vue`

### 投后事项
- 组件文件：`src/views/fundPlat/afterVote/index.vue`, `src/views/fundPlat/afterVote/voteForm.vue`
- `POST /afterVote/afterList` | 接口名：`列表` | 函数：`afterList` | API文件：`src/api/ei-web/afterVote.js:10` | 来源组件：`src/views/fundPlat/afterVote/index.vue`
- `POST /afterVote/addAfterVote` | 接口名：`基金-投后表决事项新增、编辑` | 函数：`addAfterVote` | API文件：`src/api/ei-web/afterVote.js:25` | 来源组件：`src/views/fundPlat/afterVote/index.vue`
- `GET /afterVote/fundDetail/${id}` | 接口名：`基金-投后投委会详情` | 函数：`afterDetail` | API文件：`src/api/ei-web/afterVote.js:54` | 来源组件：`src/views/fundPlat/afterVote/index.vue`、`src/views/fundPlat/afterVote/voteForm.vue`
- `DELETE /afterVote/fundDelete/${id}` | 接口名：`删除` | 函数：`fundDelete` | API文件：`src/api/ei-web/afterVote.js:73` | 来源组件：`src/views/fundPlat/afterVote/index.vue`
- `GET /fundSeal/page` | 接口名：`用印申请表列表` | 函数：`fundSealPage` | API文件：`src/api/ei-web/afterVote.js:104` | 来源组件：`src/views/fundPlat/afterVote/voteForm.vue`
- `GET /fund/initAfter` | 接口名：`基金投后表决事项` | 函数：`fundInitAfter` | API文件：`src/api/ei-web/afterVote.js:111` | 来源组件：`src/views/fundPlat/afterVote/voteForm.vue`

### 定期报告
- 组件文件：`src/views/fundPlat/periodicRep/index.vue`, `src/api/ei-web/afterReport.js`
- `GET /taskFill/detail/${id}` | 接口名：`任务填报详情` | 函数：`taskDetail` | API文件：`src/api/ei-web/taskFill.js:17` | 来源组件：`src/views/fundPlat/periodicRep/index.vue`
- `GET /epValueRpt/list` | 接口名：`定期分析报告分页` | 函数：`epValuRptList` | API文件：`src/api/ei-web/externalProj.js:181` | 来源组件：`src/views/fundPlat/periodicRep/index.vue`
- `POST /epValueRpt/add` | 接口名：`保存定期分析报告` | 函数：`saveEpValuRptInfo` | API文件：`src/api/ei-web/externalProj.js:188` | 来源组件：`src/views/fundPlat/periodicRep/index.vue`
- `POST /epValueRpt/delete/${id}` | 接口名：`删除定期分析报告` | 函数：`deleteEpValuRpt` | API文件：`src/api/ei-web/externalProj.js:195` | 来源组件：`src/views/fundPlat/periodicRep/index.vue`
- `POST /afterReport/list` | 接口名：`投后管理报告列表` | 函数：`afterReportList` | API文件：`src/api/ei-web/afterReport.js:22` | 来源组件：`src/api/ei-web/afterReport.js`
- `GET /afterReport/generateFund/${id}` | 接口名：`根据基金id获取基金投后报告` | 函数：`afterReportGenerateFund` | API文件：`src/api/ei-web/afterReport.js:31` | 来源组件：`src/api/ei-web/afterReport.js`
- `GET /afterReport/detail/${id}` | 接口名：`获取投后管理报告详情` | 函数：`afterReportDetail` | API文件：`src/api/ei-web/afterReport.js:39` | 来源组件：`src/api/ei-web/afterReport.js`
- `POST /afterReport/add` | 接口名：`新增投后管理报告` | 函数：`afterReportAdd` | API文件：`src/api/ei-web/afterReport.js:48` | 来源组件：`src/api/ei-web/afterReport.js`
- `GET /afterReport/sendNotice?id=${id}` | 接口名：`投后报告上次终版报告后发送知会` | 函数：`sendNotice` | API文件：`src/api/ei-web/afterReport.js:55` | 来源组件：`src/api/ei-web/afterReport.js`
- `GET /afterReport/exportCompanyReport` | 接口名：`导出企业投后管理报告` | 函数：`afterReportExportCompanyReport` | API文件：`src/api/ei-web/afterReport.js:62` | 来源组件：`src/api/ei-web/afterReport.js`
- `DELETE /afterReport/delete/${id}` | 接口名：`删除投后管理报告` | 函数：`afterReportDelete` | API文件：`src/api/ei-web/afterReport.js:72` | 来源组件：`src/api/ei-web/afterReport.js`
- `GET /afterReport/generateCompany` | 接口名：`根据企业id  生成企业投后报告数据` | 函数：`afterReportGenerateCompany` | API文件：`src/api/ei-web/afterReport.js:81` | 来源组件：`src/api/ei-web/afterReport.js`

### 投后管理报告
- 组件文件：`src/views/fundPlat/afterInvestment/index.vue`, `src/views/fundPlat/afterInvestment/voteForm.vue`
- `POST /afterReport/list` | 接口名：`投后管理报告列表` | 函数：`afterReportList` | API文件：`src/api/ei-web/afterReport.js:22` | 来源组件：`src/views/fundPlat/afterInvestment/index.vue`
- `POST /afterReport/add` | 接口名：`新增投后管理报告` | 函数：`afterReportAdd` | API文件：`src/api/ei-web/afterReport.js:48` | 来源组件：`src/views/fundPlat/afterInvestment/index.vue`
- `GET /afterReport/sendNotice?id=${id}` | 接口名：`投后报告上次终版报告后发送知会` | 函数：`sendNotice` | API文件：`src/api/ei-web/afterReport.js:55` | 来源组件：`src/views/fundPlat/afterInvestment/index.vue`
- `GET /afterReport/exportCompanyReport` | 接口名：`导出企业投后管理报告` | 函数：`afterReportExportCompanyReport` | API文件：`src/api/ei-web/afterReport.js:62` | 来源组件：`src/views/fundPlat/afterInvestment/index.vue`
- `DELETE /afterReport/delete/${id}` | 接口名：`删除投后管理报告` | 函数：`afterReportDelete` | API文件：`src/api/ei-web/afterReport.js:72` | 来源组件：`src/views/fundPlat/afterInvestment/index.vue`
- `GET /afterReport/generateFund/${id}` | 接口名：`根据基金id获取基金投后报告` | 函数：`afterReportGenerateFund` | API文件：`src/api/ei-web/afterReport.js:31` | 来源组件：`src/views/fundPlat/afterInvestment/voteForm.vue`
- `GET /afterReport/detail/${id}` | 接口名：`获取投后管理报告详情` | 函数：`afterReportDetail` | API文件：`src/api/ei-web/afterReport.js:39` | 来源组件：`src/views/fundPlat/afterInvestment/voteForm.vue`

### 基金分配
- 组件文件：`src/views/fundPlat/fundallocation/index.vue`, `src/views/fundPlat/fundallocation/components/update.vue`, `src/views/fundPlat/fundallocation/components/updatedetail.vue`
- `POST /accountDetail/list` | 接口名：`基金分配列表` | 函数：`accountDetaillist` | API文件：`src/api/zijijin/index.js:219` | 来源组件：`src/views/fundPlat/fundallocation/index.vue`
- `GET /accountDetail/totalDetail` | 接口名：`详情` | 函数：`accountTotal` | API文件：`src/api/zijijin/index.js:226` | 来源组件：`src/views/fundPlat/fundallocation/index.vue`
- `GET /accountDetail/delete?pkId=${id}` | 接口名：`删除` | 函数：`accountDetailDel` | API文件：`src/api/zijijin/index.js:420` | 来源组件：`src/views/fundPlat/fundallocation/index.vue`
- `GET /allocation/detailAllocation/${id}` | 接口名：`获取基金分配详情` | 函数：`allocationdetailAllocation` | API文件：`src/api/ei-web/projPart.js:1308` | 来源组件：`src/views/fundPlat/fundallocation/index.vue`
- `POST /inveDetail/list` | 接口名：`列表` | 函数：`inveDetaillist` | API文件：`src/api/zijijin/index.js:242` | 来源组件：`src/views/fundPlat/fundallocation/components/update.vue`、`src/views/fundPlat/fundallocation/components/updatedetail.vue`
- `POST /accountDetail/add` | 接口名：`新增` | 函数：`accountDetailAdd` | API文件：`src/api/ei-web/projPart.js:1239` | 来源组件：`src/views/fundPlat/fundallocation/components/update.vue`
- `POST /accountDetail/update` | 接口名：`编辑` | 函数：`accountDetailUpdate` | API文件：`src/api/ei-web/projPart.js:1246` | 来源组件：`src/views/fundPlat/fundallocation/components/update.vue`
- `GET /accountDetail/detail?pkId=${id}` | 接口名：`详情` | 函数：`accountDetail` | API文件：`src/api/ei-web/projPart.js:1314` | 来源组件：`src/views/fundPlat/fundallocation/components/update.vue`、`src/views/fundPlat/fundallocation/components/updatedetail.vue`
- `POST /allocation/addAllocation` | 接口名：`新增基金分配` | 函数：`allocationaddAllocation` | API文件：`src/api/ei-web/projPart.js:1232` | 来源组件：`src/views/fundPlat/fundallocation/components/updatedetail.vue`

### 退出决策
- 组件文件：`src/api/jincai/fundPlat/apiServer.js`
- `POST ${api.urlApi}addfundQuitApplyList` | 接口名：`新增退出決策` | 函数：`addfundQuitApplyList` | API文件：`src/api/jincai/fundPlat/apiServer.js:517` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `GET ${api.urlApi}selectfundQuitApplyList?pageSize=${params.pageSize ? params.pageSize : 10
      }&currPage=${params.currPage ? params.currPage : 1}&projId=${params.projId
      }&status=${params.status ? params.status : ''}` | 接口名：`分页查询退出決策` | 函数：`selectfundQuitApplyList` | API文件：`src/api/jincai/fundPlat/apiServer.js:507` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `GET ${api.urlApi}selectfundQuitApplyDetail?appId=${params.appId}` | 接口名：`获取退出決策详情` | 函数：`selectfundQuitApplyDetail` | API文件：`src/api/jincai/fundPlat/apiServer.js:594` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST ${api.urlApi}updatefundQuitApplyList` | 接口名：`修改退出決策` | 函数：`updatefundQuitApplyList` | API文件：`src/api/jincai/fundPlat/apiServer.js:533` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`

### 文件库
- 组件文件：`src/views/fundPlat/mujijin/component/baseChangeRecord.vue`
- `POST /handleRecord/list` | 接口名：`变更记录列表` | 函数：`recordList` | API文件：`src/api/mujijin/index.js:309` | 来源组件：`src/views/fundPlat/mujijin/component/baseChangeRecord.vue`

# 项目管理（PreProject 接口清单）

## 说明
- 入口页来自 routerMap 里的 PreProject -> ResourcePool/index。
- 页面本身没有 Title/value-title；一级模块归到项目管理，二级模块使用路由/页面定位名 PreProject。
- 接口统计范围为入口页自身，以及模板里实际启用、且位于 src/views 下的直接 import 组件。

## 入口文件
- `src/router/index.js`
- `src/views/ResourcePool/index.vue`

## 模块接口

### PreProject
- 组件文件：`src/views/ResourcePool/index.vue`, `src/views/ResourcePool/components/FilterBox.vue`, `src/views/ResourcePool/components/DialogueForm.vue`, `src/views/ResourcePool/components/ProjectList.vue`, `src/views/ResourcePool/components/FormPage.vue`, `src/views/ResourcePool/components/AppcationList.vue`, `src/views/ResourcePool/components/ProjectStock.vue`, `src/views/ResourcePool/components/detail.vue`, `src/views/ResourcePool/components/trackRecord/trackForm.vue`, `src/views/ResourcePool/components/trackRecord/list.vue`, `src/views/ResourcePool/components/processDialog.vue`, `src/views/ResourcePool/components/trackRecord/components/update.vue`, `src/api/ei-web/common.js`
- `POST /back/resourceListExport` | 接口名：`资源池列表导出` | 函数：`resourceListExport` | API文件：`src/api/ei-web/resourcePool.js:77` | 来源组件：`src/views/ResourcePool/index.vue`
- `POST /back/addResouce` | 接口名：`新增资源池` | 函数：`addResouce` | API文件：`src/api/ei-web/resourcePool.js:155` | 来源组件：`src/views/ResourcePool/components/DialogueForm.vue`
- `GET /back/detail` | 接口名：`获取项目返投信息表详情` | 函数：`detailReturnProj` | API文件：`src/api/ei-web/reinvestment.js:37` | 来源组件：`src/views/ResourcePool/components/DialogueForm.vue`、`src/views/ResourcePool/components/ProjectList.vue`
- `DELETE /proj/deletePool/${id}` | 接口名：`删除资源池` | 函数：`deleteProject` | API文件：`src/api/ei-web/resourcePool.js:19` | 来源组件：`src/views/ResourcePool/components/ProjectList.vue`
- `GET /proj/companyInfo/${enterpriseId}` | 接口名：`获取入库申请企业信息` | 函数：`getStockInfo` | API文件：`src/api/ei-web/resourcePool.js:26` | 来源组件：`src/views/ResourcePool/components/ProjectList.vue`
- `POST /proj/applyList` | 接口名：`资源池申请列表` | 函数：`getResourceList` | API文件：`src/api/ei-web/resourcePool.js:122` | 来源组件：`src/views/ResourcePool/components/ProjectList.vue`
- `POST /back/resourceList` | 接口名：`资源池列表` | 函数：`BackListData` | API文件：`src/api/ei-web/resourcePool.js:148` | 来源组件：`src/views/ResourcePool/components/ProjectList.vue`
- `DELETE /back/deletePool/${id}` | 接口名：`资源池删除` | 函数：`deletePool` | API文件：`src/api/ei-web/resourcePool.js:162` | 来源组件：`src/views/ResourcePool/components/ProjectList.vue`
- `POST /back/addPoolApply` | 接口名：`资源池入库申请` | 函数：`addPoolApply` | API文件：`src/api/ei-web/resourcePool.js:182` | 来源组件：`src/views/ResourcePool/components/ProjectList.vue`
- `POST /back/innovateFund` | 接口名：`项目出资主体列表` | 函数：`innovateFund` | API文件：`src/api/ei-web/resourcePool.js:168` | 来源组件：`src/views/ResourcePool/components/FormPage.vue`
- `POST /proj/notInHZList` | 接口名：`不属于杭州市内的项目` | 函数：`notInHZList` | API文件：`src/api/ei-web/externalProj.js:10` | 来源组件：`src/views/ResourcePool/components/FormPage.vue`
- `GET /projDecision/sumInvestAmount` | 接口名：`累计已投金额` | 函数：`sumInvestAmount` | API文件：`src/api/ei-web/externalProj.js:77` | 来源组件：`src/views/ResourcePool/components/FormPage.vue`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`getfundInfo` | API文件：`src/api/ei-web/resourcePool.js:43` | 来源组件：`src/views/ResourcePool/components/ProjectStock.vue`、`src/views/ResourcePool/components/detail.vue`
- `GET /commtGics/selectGicsListInfo` | 接口名：`获取所属行业` | 函数：`getIndustryInfo` | API文件：`src/api/ei-web/resourcePool.js:58` | 来源组件：`src/views/ResourcePool/components/detail.vue`
- `DELETE /track/delete` | 接口名：`删除基金走访/项目跟踪接口` | 函数：`trackDel` | API文件：`src/api/mujijin/index.js:368` | 来源组件：`src/views/ResourcePool/components/trackRecord/trackForm.vue`、`src/views/ResourcePool/components/trackRecord/list.vue`
- `POST /track/synergyProjList` | 接口名：`项目跟踪` | 函数：`trackProjList` | API文件：`src/api/mujijin/index.js:332` | 来源组件：`src/views/ResourcePool/components/trackRecord/list.vue`
- `POST /track/add` | 接口名：`新增基金走访/项目跟踪、资源池走访` | 函数：`trackAdd` | API文件：`src/api/mujijin/index.js:341` | 来源组件：`src/views/ResourcePool/components/trackRecord/components/update.vue`
- `POST /track/update` | 接口名：`修改基金走访/项目跟踪接口` | 函数：`trackUpdate` | API文件：`src/api/mujijin/index.js:350` | 来源组件：`src/views/ResourcePool/components/trackRecord/components/update.vue`
- `GET /track/detail` | 接口名：`获取基金走访/项目跟踪接口详情` | 函数：`trackDetail` | API文件：`src/api/mujijin/index.js:359` | 来源组件：`src/views/ResourcePool/components/trackRecord/components/update.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

# 项目管理（ProjectManage 接口清单）

## 说明
- 入口页来自 routerMap 里的 ProjectManage -> projPart/projList/tab。
- 一级模块归到项目管理；二级模块使用 el-tab-pane 的 label。
- 默认只统计 tab 对应页面组件里直接 import 的 @/api 接口，不递归其子组件。

## 入口文件
- `src/router/index.js`
- `src/views/projPart/projList/tab.vue`

## 模块接口

### 投前项目列表
- 组件文件：`src/views/projPart/projList/index.vue`, `src/views/projPart/projList/card/index.vue`, `src/views/projPart/projList/Modify.vue`, `src/api/ei-web/common.js`
- `POST /back/preProjList` | 接口名：`投前项目列表` | 函数：`preProjList` | API文件：`src/api/project/index.js:11` | 来源组件：`src/views/projPart/projList/index.vue`
- `POST /afterFunder/list` | 接口名：`投后出资主体列表` | 函数：`afterFunderList` | API文件：`src/api/ei-web/resourcePool.js:50` | 来源组件：`src/views/projPart/projList/index.vue`
- `DELETE /proj/delete/${params.id}` | 接口名：`删除项目信息` | 函数：`projDel` | API文件：`src/api/project/index.js:110` | 来源组件：`src/views/projPart/projList/card/index.vue`
- `PUT /proj/updateProjStatus` | 接口名：`更新项目状态` | 函数：`updateProjStatus` | API文件：`src/api/project/index.js:239` | 来源组件：`src/views/projPart/projList/card/index.vue`
- `POST /projStop/save` | 接口名：`保存基金注销详细信息` | 函数：`saveStop` | API文件：`src/api/project/index.js:247` | 来源组件：`src/views/projPart/projList/card/index.vue`
- `POST /projStop/recover` | 接口名：`暂缓恢复` | 函数：`recoverStop` | API文件：`src/api/project/index.js:255` | 来源组件：`src/views/projPart/projList/card/index.vue`
- `POST /proj/addProj` | 接口名：`项目新增/更新/申请入库` | 函数：`projInfoSave` | API文件：`src/api/project/index.js:53` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `GET /proj/detail/${id}` | 接口名：`获取项目详情` | 函数：`projInfoDetail` | API文件：`src/api/project/index.js:62` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `POST ${api.urlApi}BPI/FUND/saveEntBaseInfo` | 接口名：`保存企业详细信息` | 函数：`saveEntBaseInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:339` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `GET /commtGics/selectGicsListInfo` | 接口名：`获取所属行业` | 函数：`selectGicsListInfo` | API文件：`src/api/zijijin/index.js:760` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `GET /commTNew/getCommTNewList?id=${id}` | 接口名：`查询战略性新兴产业` | 函数：`getCommTNewList` | API文件：`src/api/zijijin/index.js:768` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 投后项目列表
- 组件文件：`src/views/projPart/projList/enterprise.vue`, `src/views/projPart/projList/card1/index.vue`, `src/views/projPart/projList/Modify.vue`, `src/api/ei-web/common.js`
- `POST /proj/afterList` | 接口名：`企业维度列表` | 函数：`projafterList` | API文件：`src/api/project/index.js:38` | 来源组件：`src/views/projPart/projList/enterprise.vue`
- `POST /afterFunder/list` | 接口名：`投后出资主体列表` | 函数：`afterFunderList` | API文件：`src/api/ei-web/resourcePool.js:50` | 来源组件：`src/views/projPart/projList/enterprise.vue`
- `POST /proj/addProj` | 接口名：`项目新增/更新/申请入库` | 函数：`projInfoSave` | API文件：`src/api/project/index.js:53` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `GET /proj/detail/${id}` | 接口名：`获取项目详情` | 函数：`projInfoDetail` | API文件：`src/api/project/index.js:62` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `POST ${api.urlApi}BPI/FUND/saveEntBaseInfo` | 接口名：`保存企业详细信息` | 函数：`saveEntBaseInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:339` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `GET /commtGics/selectGicsListInfo` | 接口名：`获取所属行业` | 函数：`selectGicsListInfo` | API文件：`src/api/zijijin/index.js:760` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `GET /commTNew/getCommTNewList?id=${id}` | 接口名：`查询战略性新兴产业` | 函数：`getCommTNewList` | API文件：`src/api/zijijin/index.js:768` | 来源组件：`src/views/projPart/projList/Modify.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

# 投前管理（投前管理详情接口清单）

## 说明
- 页面入口来自 src/router 中的 /projDetail 路由，实际页面为 src/views/projPart/projDetail/index.vue。
- 一级模块归到投前管理；二级模块使用页面 Title/value-title。
- 仅统计标题模块下实际启用、且位于 src/views 下的组件文件里直接 import 的 @/api 接口。

## 入口文件
- `src/router/index.js`
- `src/views/projPart/projDetail/index.vue`

## 模块接口

### 基本信息
- 组件文件：`src/views/projPart/projInfo/index.vue`, `src/api/ei-web/projPart.js`, `src/api/mujijin/index.js`, `src/api/project/index.js`, `src/api/zijijin/index.js`
- `POST /back/addPoolApply` | 接口名：`资源池入库申请` | 函数：`addPoolApply` | API文件：`src/api/ei-web/resourcePool.js:182` | 来源组件：`src/views/projPart/projInfo/index.vue`
- `GET /fundInfo/cashRegister/${id}` | 接口名：`获取基金现金流登记详细信息` | 函数：`fundInfocashRegister` | API文件：`src/api/ei-web/projPart.js:145` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /fundInfo/saveCashRegister` | 接口名：`基金现金流登记保存` | 函数：`fundInfosaveCashRegister` | API文件：`src/api/ei-web/projPart.js:1763` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /fundInfo/list` | 接口名：`基金信息列表` | 函数：`fundInfoList` | API文件：`src/api/mujijin/index.js:12` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/allFundList` | 接口名：`基金信息列表` | 函数：`allFundList` | API文件：`src/api/mujijin/index.js:21` | 来源组件：`src/api/mujijin/index.js`
- `POST fundInfo/cashRegisterList` | 接口名：`基金现金流登记列表` | 函数：`fundInfocashRegisterList` | API文件：`src/api/mujijin/index.js:28` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/add` | 接口名：`新增基金信息` | 函数：`fundInfoSave` | API文件：`src/api/mujijin/index.js:71` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/addSubFund` | 接口名：`修改专项子基金` | 函数：`addSubFund` | API文件：`src/api/mujijin/index.js:79` | 来源组件：`src/api/mujijin/index.js`
- `GET /fundInfo/detail?fundId=${id}` | 接口名：`获取基金信息详情` | 函数：`fundInfoDetail` | API文件：`src/api/mujijin/index.js:87` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/updateStatus` | 接口名：`更新基金状态` | 函数：`fundInfoupdateStatus` | API文件：`src/api/mujijin/index.js:102` | 来源组件：`src/api/mujijin/index.js`
- `GET fundInfo/getHeadInfo/${id}` | 接口名：`获取基金头部信息` | 函数：`fundHeadInfo` | API文件：`src/api/mujijin/index.js:303` | 来源组件：`src/api/mujijin/index.js`
- `DELETE /fundInfo/deleteInfo/${fundId}` | 接口名：`删除基金` | 函数：`fundDelete` | API文件：`src/api/project/index.js:262` | 来源组件：`src/api/project/index.js`
- `POST /fundInfo/subList` | 接口名：`子基金列表` | 函数：`fundInfoSubList` | API文件：`src/api/zijijin/index.js:11` | 来源组件：`src/api/zijijin/index.js`
- `GET /fundInfo/subDetail` | 接口名：`获取基金信息详情` | 函数：`childFundDetail` | API文件：`src/api/zijijin/index.js:37` | 来源组件：`src/api/zijijin/index.js`

### 项目立项
- 组件文件：`src/views/projPart/fundestablishment/index.vue`, `src/views/projPart/fundestablishment/components/update.vue`, `src/views/projPart/fundestablishment/components/updatedetail.vue`, `src/api/ei-web/common.js`, `src/api/ei-web/projAppInfo.js`, `src/api/jincai/fundPlat/apiServer.js`
- `POST /meetingDetail/projAppList` | 接口名：`项目立项列表` | 函数：`meetingDetailProjAppList` | API文件：`src/api/zijijin/index.js:157` | 来源组件：`src/views/projPart/fundestablishment/index.vue`
- `GET /meetingDetail/projAppDetail/${detailId}` | 接口名：`项目立项详情` | 函数：`meetingDetailprojMeetingDetail` | API文件：`src/api/zijijin/index.js:171` | 来源组件：`src/views/projPart/fundestablishment/index.vue`、`src/views/projPart/fundestablishment/components/update.vue`
- `DELETE /meetingDetail/delete/${detailId}` | 接口名：`议案删除` | 函数：`meetingDetailprojMeetingDelete` | API文件：`src/api/zijijin/index.js:177` | 来源组件：`src/views/projPart/fundestablishment/index.vue`
- `GET /backUp/getBaseInfo?businessId=${businessId}&businessType=${businessType}` | 接口名：`返回基本信息` | 函数：`backUpgetBaseInfo` | API文件：`src/api/ei-web/projPart.js:93` | 来源组件：`src/views/projPart/fundestablishment/index.vue`、`src/views/projPart/fundestablishment/components/update.vue`、`src/views/projPart/fundestablishment/components/updatedetail.vue`
- `GET /result/detailInfo` | 接口名：`获取会议管理-会议结果-会议结果录入详情` | 函数：`resultDetail` | API文件：`src/api/ei-web/projPart.js:244` | 来源组件：`src/views/projPart/fundestablishment/index.vue`
- `POST /backUp/saveBaseInfo` | 接口名：`基本信息保存接口` | 函数：`backUpsaveBaseInfo` | API文件：`src/api/ei-web/projPart.js:78` | 来源组件：`src/views/projPart/fundestablishment/components/update.vue`、`src/views/projPart/fundestablishment/components/updatedetail.vue`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`getfundInfo` | API文件：`src/api/ei-web/resourcePool.js:43` | 来源组件：`src/views/projPart/fundestablishment/components/update.vue`
- `POST /meetingDetail/addProjApp` | 接口名：`新增项目立项` | 函数：`meetingDetailaddProjApp` | API文件：`src/api/zijijin/index.js:164` | 来源组件：`src/views/projPart/fundestablishment/components/update.vue`
- `GET meetingDetail/generateName?businessId=${projId}&meetingType=${meetingType}` | 接口名：`会议案名称获取接口` | 函数：`meetingDetailgenerateName` | API文件：`src/api/ei-web/projPart.js:58` | 来源组件：`src/views/projPart/fundestablishment/components/updatedetail.vue`
- `GET /meetingDetail/fundMeetingDetail?detailId=${detailId}&inveId=${inveId||''}` | 接口名：`基金立项详情/预审会、投决会` | 函数：`meetingDetailfundMeetingDetail` | API文件：`src/api/ei-web/projPart.js:105` | 来源组件：`src/views/projPart/fundestablishment/components/updatedetail.vue`
- `POST meetingDetail/addFundApp` | 接口名：`新增基金立项` | 函数：`meetingDetailaddFundApp` | API文件：`src/api/ei-web/projPart.js:1188` | 来源组件：`src/views/projPart/fundestablishment/components/updatedetail.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `POST /projAppInfo/updateFlow` | 接口名：`立项流程中更新` | 函数：`projAppInfoUpdateFlow` | API文件：`src/api/ei-web/common.js:110` | 来源组件：`src/api/ei-web/common.js`
- `GET /projAppInfo/detail/${id}` | 接口名：`获取项目立项信息详情` | 函数：`detail` | API文件：`src/api/ei-web/projAppInfo.js:3` | 来源组件：`src/api/ei-web/projAppInfo.js`
- `POST /projAppInfo/add` | 接口名：`新增项目立项信息` | 函数：`add` | API文件：`src/api/ei-web/projAppInfo.js:10` | 来源组件：`src/api/ei-web/projAppInfo.js`
- `POST ${api.urlApi}projAppInfo/appInfo/saveAppInfo` | 接口名：`投资决策` | 函数：`saveDecision` | API文件：`src/api/jincai/fundPlat/apiServer.js:273` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST ${api.urlApi}projAppInfo/appInfo/appInfoDetail` | 接口名：`投资决策详情` | 函数：`detailDecision` | API文件：`src/api/jincai/fundPlat/apiServer.js:281` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`

### 项目尽调
- 组件文件：`src/views/projPart/investigate/index.vue`, `src/views/projPart/investigate/form.vue`
- `POST /surveyPlan/list` | 接口名：`项目尽调列表` | 函数：`list` | API文件：`src/api/ei-web/surveyPlan.js:3` | 来源组件：`src/views/projPart/investigate/index.vue`
- `POST /surveyPlan/add` | 接口名：`项目尽调新增` | 函数：`add` | API文件：`src/api/ei-web/surveyPlan.js:18` | 来源组件：`src/views/projPart/investigate/index.vue`
- `DELETE /surveyPlan/delete/${id}` | 接口名：`项目尽调删除` | 函数：`del` | API文件：`src/api/ei-web/surveyPlan.js:26` | 来源组件：`src/views/projPart/investigate/index.vue`
- `GET /surveyPlan/detail/${id}` | 接口名：`获取项目尽调详情` | 函数：`detail` | API文件：`src/api/ei-web/surveyPlan.js:11` | 来源组件：`src/views/projPart/investigate/form.vue`

### 所属企业预审会
- 组件文件：`src/views/projPart/projInveMeeting/index.vue`, `src/views/projPart/projInveMeeting/components/update.vue`, `src/views/projPart/projInveMeeting/components/updatedetail.vue`, `src/views/projPart/projInveMeeting/components/feedback.vue`, `src/api/ei-web/common.js`, `src/api/ei-web/fundDetail.js`, `src/api/ei-web/projPart.js`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/projPart/projInveMeeting/index.vue`
- `GET /meetingDetail/fundMeetingDelete?detailId=${id}` | 接口名：`基金议案详情` | 函数：`meetingDetailfundMeetingDelete` | API文件：`src/api/zijijin/index.js:384` | 来源组件：`src/views/projPart/projInveMeeting/index.vue`
- `GET /backUp/getBaseInfo?businessId=${businessId}&businessType=${businessType}` | 接口名：`返回基本信息` | 函数：`backUpgetBaseInfo` | API文件：`src/api/ei-web/projPart.js:93` | 来源组件：`src/views/projPart/projInveMeeting/index.vue`、`src/views/projPart/projInveMeeting/components/update.vue`、`src/views/projPart/projInveMeeting/components/updatedetail.vue`、`src/views/projPart/projInveMeeting/components/feedback.vue`
- `GET /meetingDetail/projMeetingDetail?detailId=${detailId}&inveId=${inveId||''}` | 接口名：`项目预审会、投决会` | 函数：`meetingDetailprojMeetingDetail` | API文件：`src/api/ei-web/projPart.js:111` | 来源组件：`src/views/projPart/projInveMeeting/index.vue`、`src/views/projPart/projInveMeeting/components/update.vue`
- `GET /result/detailInfo` | 接口名：`获取会议管理-会议结果-会议结果录入详情` | 函数：`resultDetail` | API文件：`src/api/ei-web/projPart.js:244` | 来源组件：`src/views/projPart/projInveMeeting/index.vue`
- `POST /backUp/saveBaseInfo` | 接口名：`基本信息保存接口` | 函数：`backUpsaveBaseInfo` | API文件：`src/api/ei-web/projPart.js:78` | 来源组件：`src/views/projPart/projInveMeeting/components/update.vue`
- `GET /meetingDetail/initMeetingDetail` | 接口名：`基金预审会的最新审核的数据` | 函数：`initMeetingDetail` | API文件：`src/api/ei-web/projPart.js:117` | 来源组件：`src/views/projPart/projInveMeeting/components/update.vue`
- `GET /meetingDetail/getDeptManager` | 接口名：`获取当前登录人的部门总监` | 函数：`meetingDetailgetDeptManager` | API文件：`src/api/ei-web/projPart.js:1146` | 来源组件：`src/views/projPart/projInveMeeting/components/update.vue`
- `POST /meetingDetail/addProjMeeting` | 接口名：`项目保存预审会` | 函数：`meetingDetailaddProjMeeting` | API文件：`src/api/ei-web/projPart.js:1160` | 来源组件：`src/views/projPart/projInveMeeting/components/update.vue`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`getfundInfo` | API文件：`src/api/ei-web/resourcePool.js:43` | 来源组件：`src/views/projPart/projInveMeeting/components/update.vue`
- `GET /fundInfo/detail?fundId=${id}` | 接口名：`获取基金信息详情` | 函数：`fundInfoDetail` | API文件：`src/api/mujijin/index.js:87` | 来源组件：`src/views/projPart/projInveMeeting/components/updatedetail.vue`
- `POST /inveDetail/list` | 接口名：`列表` | 函数：`inveDetaillist` | API文件：`src/api/zijijin/index.js:242` | 来源组件：`src/views/projPart/projInveMeeting/components/updatedetail.vue`
- `GET meetingDetail/generateName?businessId=${projId}&meetingType=${meetingType}` | 接口名：`会议案名称获取接口` | 函数：`meetingDetailgenerateName` | API文件：`src/api/ei-web/projPart.js:58` | 来源组件：`src/views/projPart/projInveMeeting/components/updatedetail.vue`
- `GET /meetingDetail/fundMeetingDetail?detailId=${detailId}&inveId=${inveId||''}` | 接口名：`基金立项详情/预审会、投决会` | 函数：`meetingDetailfundMeetingDetail` | API文件：`src/api/ei-web/projPart.js:105` | 来源组件：`src/views/projPart/projInveMeeting/components/updatedetail.vue`
- `GET /investMeeting/detail/?detailId=${detailId}&meetingId=${meetingId}` | 接口名：`会议管理获取详情` | 函数：`investMeetingdetail` | API文件：`src/api/ei-web/projPart.js:192` | 来源组件：`src/views/projPart/projInveMeeting/components/updatedetail.vue`、`src/views/projPart/projInveMeeting/components/feedback.vue`
- `GET /meetingDetail/riskDeatil?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}&inveId=${inveId}` | 接口名：`获取议案价值与风险判断表详情` | 函数：`meetingDetailriskDeatil` | API文件：`src/api/ei-web/projPart.js:157` | 来源组件：`src/views/projPart/projInveMeeting/components/feedback.vue`
- `GET /meetingDetail/financeDeatil?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}&inveId=${inveId}` | 接口名：`获取财务信息` | 函数：`meetingDetailfinanceDeatil` | API文件：`src/api/ei-web/projPart.js:169` | 来源组件：`src/views/projPart/projInveMeeting/components/feedback.vue`
- `GET /meetingDetail/termsDeatil?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}&inveId=${inveId}` | 接口名：`获取拟定主要条款信息` | 函数：`meetingDetailtermsDeatil` | API文件：`src/api/ei-web/projPart.js:175` | 来源组件：`src/views/projPart/projInveMeeting/components/feedback.vue`
- `POST /meetingDetail/resultFeedBack` | 接口名：`基金投资决策结果反馈` | 函数：`meetingDetailresultFeedBack` | API文件：`src/api/ei-web/projPart.js:237` | 来源组件：`src/views/projPart/projInveMeeting/components/feedback.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `POST /meetingDetail/addFundInvestmentMeeting` | 接口名：`基金投委会` | 函数：`addFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:65` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /meetingDetail/pageFundInvestmentMeeting` | 接口名：`基金投委会分页` | 函数：`pageFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:73` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /meetingDetail/detailFundInvestmentMeeting` | 接口名：`基金投委会详情` | 函数：`detailFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:81` | 来源组件：`src/api/ei-web/fundDetail.js`
- `DELETE /meetingDetail/deleteFundInvestmentMeeting` | 接口名：`删除基金投委会` | 函数：`deleteFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:89` | 来源组件：`src/api/ei-web/fundDetail.js`
- `POST /meetingDetail/addPartyMeeting` | 接口名：`保存党委会` | 函数：`addCpMeeting` | API文件：`src/api/ei-web/projPart.js:1037` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /meetingDetail/partyMeetingPage` | 接口名：`党委会分页` | 函数：`partyMeetinglist` | API文件：`src/api/ei-web/projPart.js:1061` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /meetingDetail/detailPartyMeetResolution?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}` | 接口名：`党委会详情` | 函数：`detailPartyMeetResolution` | API文件：`src/api/ei-web/projPart.js:1084` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/addPreMeeting` | 接口名：`保存预审会` | 函数：`meetingDetailaddPreMeeting` | API文件：`src/api/ei-web/projPart.js:1112` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/preMeetinglist` | 接口名：`预审会列表` | 函数：`meetingDetailpreMeetinglist` | API文件：`src/api/ei-web/projPart.js:1399` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /meetingDetail/deletePreMeeting/${id}` | 接口名：`删除预审会议` | 函数：`meetingDetaildeletePreMeeting` | API文件：`src/api/ei-web/projPart.js:1406` | 来源组件：`src/api/ei-web/projPart.js`

### 专家评审
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`

### 所属企业投决会
- 组件文件：`src/views/projPart/projInveVoteMeeting/index.vue`, `src/views/projPart/projInveVoteMeeting/components/update.vue`, `src/api/ei-web/common.js`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`
- `GET /meetingDetail/fundMeetingDelete?detailId=${id}` | 接口名：`基金议案详情` | 函数：`meetingDetailfundMeetingDelete` | API文件：`src/api/zijijin/index.js:384` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`
- `GET /backUp/getBaseInfo?businessId=${businessId}&businessType=${businessType}` | 接口名：`返回基本信息` | 函数：`backUpgetBaseInfo` | API文件：`src/api/ei-web/projPart.js:93` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`、`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /meetingDetail/fundMeetingDetail?detailId=${detailId}&inveId=${inveId||''}` | 接口名：`基金立项详情/预审会、投决会` | 函数：`meetingDetailfundMeetingDetail` | API文件：`src/api/ei-web/projPart.js:105` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`
- `GET /investMeeting/detail/?detailId=${detailId}&meetingId=${meetingId}` | 接口名：`会议管理获取详情` | 函数：`investMeetingdetail` | API文件：`src/api/ei-web/projPart.js:192` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`
- `POST /backUp/saveBaseInfo` | 接口名：`基本信息保存接口` | 函数：`backUpsaveBaseInfo` | API文件：`src/api/ei-web/projPart.js:78` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /meetingDetail/projMeetingDetail?detailId=${detailId}&inveId=${inveId||''}` | 接口名：`项目预审会、投决会` | 函数：`meetingDetailprojMeetingDetail` | API文件：`src/api/ei-web/projPart.js:111` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /meetingDetail/initMeetingDetail` | 接口名：`基金预审会的最新审核的数据` | 函数：`initMeetingDetail` | API文件：`src/api/ei-web/projPart.js:117` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /meetingDetail/getDeptManager` | 接口名：`获取当前登录人的部门总监` | 函数：`meetingDetailgetDeptManager` | API文件：`src/api/ei-web/projPart.js:1146` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `POST /meetingDetail/addProjDecisionMeeting` | 接口名：`保存项目投决会` | 函数：`meetingDetailaddProjDecisionMeeting` | API文件：`src/api/ei-web/projPart.js:1167` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`getfundInfo` | API文件：`src/api/ei-web/resourcePool.js:43` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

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
- 组件文件：`src/views/projPart/projInveVoteMeeting/index.vue`, `src/views/projPart/projInveVoteMeeting/components/update.vue`, `src/api/ei-web/common.js`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`
- `GET /meetingDetail/fundMeetingDelete?detailId=${id}` | 接口名：`基金议案详情` | 函数：`meetingDetailfundMeetingDelete` | API文件：`src/api/zijijin/index.js:384` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`
- `GET /backUp/getBaseInfo?businessId=${businessId}&businessType=${businessType}` | 接口名：`返回基本信息` | 函数：`backUpgetBaseInfo` | API文件：`src/api/ei-web/projPart.js:93` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`、`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /meetingDetail/fundMeetingDetail?detailId=${detailId}&inveId=${inveId||''}` | 接口名：`基金立项详情/预审会、投决会` | 函数：`meetingDetailfundMeetingDetail` | API文件：`src/api/ei-web/projPart.js:105` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`
- `GET /investMeeting/detail/?detailId=${detailId}&meetingId=${meetingId}` | 接口名：`会议管理获取详情` | 函数：`investMeetingdetail` | API文件：`src/api/ei-web/projPart.js:192` | 来源组件：`src/views/projPart/projInveVoteMeeting/index.vue`
- `POST /backUp/saveBaseInfo` | 接口名：`基本信息保存接口` | 函数：`backUpsaveBaseInfo` | API文件：`src/api/ei-web/projPart.js:78` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /meetingDetail/projMeetingDetail?detailId=${detailId}&inveId=${inveId||''}` | 接口名：`项目预审会、投决会` | 函数：`meetingDetailprojMeetingDetail` | API文件：`src/api/ei-web/projPart.js:111` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /meetingDetail/initMeetingDetail` | 接口名：`基金预审会的最新审核的数据` | 函数：`initMeetingDetail` | API文件：`src/api/ei-web/projPart.js:117` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /meetingDetail/getDeptManager` | 接口名：`获取当前登录人的部门总监` | 函数：`meetingDetailgetDeptManager` | API文件：`src/api/ei-web/projPart.js:1146` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `POST /meetingDetail/addProjDecisionMeeting` | 接口名：`保存项目投决会` | 函数：`meetingDetailaddProjDecisionMeeting` | API文件：`src/api/ei-web/projPart.js:1167` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`getfundInfo` | API文件：`src/api/ei-web/resourcePool.js:43` | 来源组件：`src/views/projPart/projInveVoteMeeting/components/update.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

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

### 资本战略委员
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`

### 资本董事会
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`

### 决策备案
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`, `src/views/projPart/projAssetsRecord/index.vue`, `src/views/projPart/projAssetsRecord/components/form.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /assetsRecord/list` | 接口名：`列表市国资委备案` | 函数：`assetsRecordList` | API文件：`src/api/ei-web/businessView.js:736` | 来源组件：`src/views/projPart/projAssetsRecord/index.vue`
- `DELETE /assetsRecord/delete/${id}` | 接口名：`删除` | 函数：`assetsRecordDelete` | API文件：`src/api/ei-web/businessView.js:759` | 来源组件：`src/views/projPart/projAssetsRecord/index.vue`
- `GET /assetsRecord/detail/${id}` | 接口名：`获取详情` | 函数：`assetsRecordDetail` | API文件：`src/api/ei-web/businessView.js:744` | 来源组件：`src/views/projPart/projAssetsRecord/components/form.vue`
- `POST /assetsRecord/save` | 接口名：`保存` | 函数：`assetsRecordSave` | API文件：`src/api/ei-web/businessView.js:751` | 来源组件：`src/views/projPart/projAssetsRecord/components/form.vue`

### 基金投决会
- 组件文件：`src/views/fundPlat/meetingCollection/index.vue`, `src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`、`src/views/fundPlat/meetingCollection/components/update.vue`
- `DELETE /meetingDetail/deleteAllMeeting` | 接口名：`删除会议` | 函数：`deleteAllMeeting` | API文件：`src/api/mujijin/index.js:461` | 来源组件：`src/views/fundPlat/meetingCollection/index.vue`
- `POST /meetingDetail/addAllMeeting` | 接口名：`会议公共接口线新增` | 函数：`addAllMeeting` | API文件：`src/api/mujijin/index.js:453` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `GET /investMeeting/meetingDetail` | 接口名：`会议公共接口` | 函数：`meetingDetail` | API文件：`src/api/mujijin/index.js:468` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/fundMeetingList` | 接口名：`基金议案列表` | 函数：`meetingDetailfundMeetingList` | API文件：`src/api/zijijin/index.js:128` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`
- `POST /meetingDetail/projMeetingList` | 接口名：`项目预审会投决会列表` | 函数：`meetingDetailProjList` | API文件：`src/api/zijijin/index.js:136` | 来源组件：`src/views/fundPlat/meetingCollection/components/update.vue`

### 协议签订
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue`, `src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue`, `src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/restockModal.vue`, `src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/hostoryList.vue`, `src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/updateCopy.vue`, `src/api/ei-web/common.js`
- `GET /contractFile/listAggree` | 接口名：`投资协议数据表列表` | 函数：`contractFilelistAggree` | API文件：`src/api/ei-web/projPart.js:823` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue`、`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/restockModal.vue`
- `DELETE /contractFile/deleteAggree/${id}` | 接口名：`删除投资协议数据表` | 函数：`contractFiledeleteAggree` | API文件：`src/api/ei-web/projPart.js:845` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue`
- `GET /contractFile/detail/${id}` | 接口名：`获取项目合同文件信息详情` | 函数：`contractFiledetail` | API文件：`src/api/ei-web/projPart.js:858` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue`、`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`getfundInfo` | API文件：`src/api/ei-web/resourcePool.js:43` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue`
- `GET /contractFile/getCode` | 接口名：`获取协议编码` | 函数：`contractFilegetCode` | API文件：`src/api/ei-web/projPart.js:888` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue`
- `POST /contractFile/addAggree` | 接口名：`新增投资协议` | 函数：`addAggree` | API文件：`src/api/ei-web/projPart.js:896` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue`、`src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/updateCopy.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 项目出资
- 组件文件：`src/views/projPart/Contributions/index.vue`, `src/views/projPart/Contributions/components/update.vue`, `src/views/projPart/Contributions/components/updatedetail.vue`, `src/views/projPart/Contributions/components/Select.vue`, `src/api/ei-web/common.js`
- `POST /payment/listProj` | 接口名：`基金投资支付列表` | 函数：`paymentlistProj` | API文件：`src/api/zijijin/index.js:191` | 来源组件：`src/views/projPart/Contributions/index.vue`
- `DELETE /payment/delete/${id}` | 接口名：`删除投资支付表（四合一）` | 函数：`paymentdelete` | API文件：`src/api/zijijin/index.js:390` | 来源组件：`src/views/projPart/Contributions/index.vue`
- `GET payment/detailFund/${id}` | 接口名：`基金/项目投资支付详情` | 函数：`paymentdetailFund` | API文件：`src/api/ei-web/projPart.js:99` | 来源组件：`src/views/projPart/Contributions/index.vue`、`src/views/projPart/Contributions/components/update.vue`、`src/views/projPart/Contributions/components/updatedetail.vue`
- `GET payment/contractInitDetail` | 接口名：`新增基金详情-出资初始化数据` | 函数：`contractInitDetail` | API文件：`src/api/ei-web/projPart.js:1209` | 来源组件：`src/views/projPart/Contributions/index.vue`、`src/views/projPart/Contributions/components/update.vue`
- `GET /meetingDetail/allMeetingList` | 接口名：`会议公共接分页` | 函数：`allMeetingList` | API文件：`src/api/mujijin/index.js:445` | 来源组件：`src/views/projPart/Contributions/index.vue`、`src/views/projPart/Contributions/components/update.vue`
- `POST /inveDetail/list` | 接口名：`列表` | 函数：`inveDetaillist` | API文件：`src/api/zijijin/index.js:242` | 来源组件：`src/views/projPart/Contributions/components/update.vue`、`src/views/projPart/Contributions/components/updatedetail.vue`
- `POST payment/addProj` | 接口名：`投资支付新增` | 函数：`paymentaddProj` | API文件：`src/api/ei-web/projPart.js:1202` | 来源组件：`src/views/projPart/Contributions/components/update.vue`
- `POST /fundMcInfoList` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/ei-web/McInfo.js:20` | 来源组件：`src/views/projPart/Contributions/components/update.vue`、`src/views/projPart/Contributions/components/updatedetail.vue`
- `POST payment/addFund` | 接口名：`投资支付新增` | 函数：`paymentaddFund` | API文件：`src/api/ei-web/projPart.js:1195` | 来源组件：`src/views/projPart/Contributions/components/updatedetail.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 文件库
- 未在对应组件文件中识别到直接 import 的 `@/api` 接口。

# 投后管理（投后管理详情接口清单）

## 说明
- 页面入口来自 src/router 中的 /businessDetail 路由，实际页面为 src/views/businessView/index.vue。
- 一级模块归到投后管理；二级模块使用页面 Title/value-title。
- 仅统计标题模块下实际启用、且位于 src/views 下的组件文件里直接 import 的 @/api 接口。

## 入口文件
- `src/router/index.js`
- `src/views/businessView/index.vue`

## 模块接口

### 企业基本信息
- 组件文件：`src/views/businessView/detail/base-detail.vue`, `src/api/ei-web/common.js`, `src/api/ei-web/fundDetail.js`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`getfundInfo` | API文件：`src/api/ei-web/resourcePool.js:43` | 来源组件：`src/views/businessView/detail/base-detail.vue`
- `GET /commtGics/selectGicsListInfo` | 接口名：`获取所属行业` | 函数：`getIndustryInfo` | API文件：`src/api/ei-web/resourcePool.js:58` | 来源组件：`src/views/businessView/detail/base-detail.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `GET /entBaseInfo/entInfoByEntId/${enteId}` | 接口名：`获取企业基本信息` | 函数：`entInfoByEntId` | API文件：`src/api/ei-web/fundDetail.js:300` | 来源组件：`src/api/ei-web/fundDetail.js`

### 财务信息
- 组件文件：`src/views/businessView/financeInfo/index.vue`, `src/views/businessView/financeInfo/components/formPage.vue`
- `GET /enteMFina/deleteEnteMFinaInfo?pkId=${pkId}` | 接口名：`财务删除` | 函数：`deleteEnteMFinaInfoNew` | API文件：`src/api/ei-web/businessView.js:683` | 来源组件：`src/views/businessView/financeInfo/index.vue`
- `POST /enteMFina/enteMFinaInfoList` | 接口名：`财务列表` | 函数：`enteMFinaInfoListNew` | API文件：`src/api/ei-web/businessView.js:698` | 来源组件：`src/views/businessView/financeInfo/index.vue`
- `POST /enteMFina/addEnteMFinaInfo` | 接口名：`财务新增` | 函数：`addEnteMFinaInfoNew` | API文件：`src/api/ei-web/businessView.js:660` | 来源组件：`src/views/businessView/financeInfo/components/formPage.vue`
- `POST /enteMFina/updateEnteMFinaInfo` | 接口名：`财务更新` | 函数：`updateEnteMFinaInfoNew` | API文件：`src/api/ei-web/businessView.js:668` | 来源组件：`src/views/businessView/financeInfo/components/formPage.vue`
- `GET /enteMFina/fundEnteMFinaInfo/detail/${pkId}` | 接口名：`财务详情` | 函数：`fundEnteMFinaInfoDetailNew` | API文件：`src/api/ei-web/businessView.js:676` | 来源组件：`src/views/businessView/financeInfo/components/formPage.vue`

### 项目走访
- 组件文件：`src/views/businessView/projVisit/index.vue`, `src/views/businessView/projVisit/components/update.vue`
- `POST /track/list` | 接口名：`基金走访` | 函数：`trackList` | API文件：`src/api/mujijin/index.js:324` | 来源组件：`src/views/businessView/projVisit/index.vue`
- `DELETE /track/delete` | 接口名：`删除基金走访/项目跟踪接口` | 函数：`trackDel` | API文件：`src/api/mujijin/index.js:368` | 来源组件：`src/views/businessView/projVisit/index.vue`
- `POST /track/add` | 接口名：`新增基金走访/项目跟踪、资源池走访` | 函数：`trackAdd` | API文件：`src/api/mujijin/index.js:341` | 来源组件：`src/views/businessView/projVisit/components/update.vue`
- `POST /track/update` | 接口名：`修改基金走访/项目跟踪接口` | 函数：`trackUpdate` | API文件：`src/api/mujijin/index.js:350` | 来源组件：`src/views/businessView/projVisit/components/update.vue`
- `GET /track/detail` | 接口名：`获取基金走访/项目跟踪接口详情` | 函数：`trackDetail` | API文件：`src/api/mujijin/index.js:359` | 来源组件：`src/views/businessView/projVisit/components/update.vue`

### 项目进展
- 组件文件：`src/views/businessView/projProcess/index.vue`, `src/views/businessView/activitiesProgress/index.vue`, `src/views/businessView/projProcess/personS.vue`, `src/views/businessView/activitiesProgress/components/quillEditora.vue`, `src/views/businessView/activitiesProgress/components/listView.vue`, `src/views/businessView/activitiesProgress/components/editText.vue`, `src/api/ei-web/businessView.js`
- `GET /projectdebriefing/list` | 接口名：`任务执行情况列表` | 函数：`projProcessList` | API文件：`src/api/ei-web/projPart.js:1835` | 来源组件：`src/views/businessView/projProcess/personS.vue`
- `POST /projectdebriefing/add` | 接口名：`新增` | 函数：`projProcessAdd` | API文件：`src/api/ei-web/projPart.js:1844` | 来源组件：`src/views/businessView/projProcess/personS.vue`
- `DELETE /projectdebriefing/delete/${id}` | 接口名：`删除` | 函数：`projProcessDel` | API文件：`src/api/ei-web/projPart.js:1860` | 来源组件：`src/views/businessView/projProcess/personS.vue`
- `POST /projectProgress/list` | 接口名：`项目进展列表` | 函数：`projectProgressList` | API文件：`src/api/ei-web/businessView.js:44` | 来源组件：`src/views/businessView/activitiesProgress/components/listView.vue`、`src/api/ei-web/businessView.js`

### 后续融资管理
- 组件文件：`src/views/businessView/Subsequentfinancing/index.vue`, `src/views/businessView/Subsequentfinancing/components/update.vue`, `src/views/businessView/Subsequentfinancing/components/updatedetail.vue`, `src/api/ei-web/common.js`
- `POST /followupFinancing/followupFinancingList` | 接口名：`获取后续融资列表` | 函数：`followupFinancingfollowupFinancingList` | API文件：`src/api/zijijin/index.js:284` | 来源组件：`src/views/businessView/Subsequentfinancing/index.vue`
- `GET /followupFinancing/delete?financingId=${id}` | 接口名：`删除信息` | 函数：`followupFinancingdelete` | API文件：`src/api/zijijin/index.js:444` | 来源组件：`src/views/businessView/Subsequentfinancing/index.vue`
- `GET /afterFunder/contributor?enterpriseId=${enterpriseId}&projId=${projId}` | 接口名：`投后出资主体列表` | 函数：`afterFunderContributor` | API文件：`src/api/project/index.js:89` | 来源组件：`src/views/businessView/Subsequentfinancing/index.vue`
- `GET /followupFinancing/detail/${id}` | 接口名：`详细信息` | 函数：`followupFinancingdetail` | API文件：`src/api/ei-web/projPart.js:1302` | 来源组件：`src/views/businessView/Subsequentfinancing/components/update.vue`、`src/views/businessView/Subsequentfinancing/components/updatedetail.vue`
- `POST /followupFinancing/save` | 接口名：`保存后续融资` | 函数：`followupFinancingsave` | API文件：`src/api/ei-web/projPart.js:1352` | 来源组件：`src/views/businessView/Subsequentfinancing/components/update.vue`、`src/views/businessView/Subsequentfinancing/components/updatedetail.vue`
- `POST proj/funderList` | 接口名：`项目出资主体列表` | 函数：`projfunderList` | API文件：`src/api/mujijin/index.js:63` | 来源组件：`src/views/businessView/Subsequentfinancing/components/update.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 委派人员管理
- 组件文件：`src/views/businessView/personnelAssignment/index.vue`, `src/views/businessView/personnelAssignment/components/update.vue`, `src/api/ei-web/common.js`, `src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `DELETE /dispatch/delete/${id}` | 接口名：`删除人员委派数据表` | 函数：`dispatchDelete` | API文件：`src/api/ei-web/personnelAssignment.js:21` | 来源组件：`src/views/businessView/personnelAssignment/index.vue`
- `GET /dispatch/list` | 接口名：`人员委派数据表列表` | 函数：`dispatchList` | API文件：`src/api/ei-web/personnelAssignment.js:28` | 来源组件：`src/views/businessView/personnelAssignment/index.vue`
- `GET /dispatch/detail/${id}` | 接口名：`获取人员委派数据表详情` | 函数：`dispatchDetail` | API文件：`src/api/ei-web/personnelAssignment.js:36` | 来源组件：`src/views/businessView/personnelAssignment/index.vue`、`src/views/businessView/personnelAssignment/components/update.vue`
- `POST /fundMcInfoList` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/ei-web/McInfo.js:20` | 来源组件：`src/views/businessView/personnelAssignment/index.vue`
- `POST /dispatch/add` | 接口名：`新增人员委派数据表` | 函数：`dispatchAdd` | API文件：`src/api/ei-web/personnelAssignment.js:4` | 来源组件：`src/views/businessView/personnelAssignment/components/update.vue`
- `POST /fundInfo/allFundList` | 接口名：`基金信息列表` | 函数：`allFundList` | API文件：`src/api/mujijin/index.js:21` | 来源组件：`src/views/businessView/personnelAssignment/components/update.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `GET /afterVote/detailMc/${id}` | 接口名：`获取详情` | 函数：`afterVotedetailMc` | API文件：`src/api/ei-web/projPart.js:231` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /afterVote/addMc` | 接口名：`新增` | 函数：`afterVoteaddMc` | API文件：`src/api/ei-web/projPart.js:1426` | 来源组件：`src/api/ei-web/projPart.js`
- `POST afterVote/listMc` | 接口名：`下属公司流程列表` | 函数：`afterVotelistMc` | API文件：`src/api/zijijin/index.js:347` | 来源组件：`src/api/zijijin/index.js`

### 投后表决事项
- 组件文件：`src/views/businessView/projAfterVote/index.vue`, `src/views/businessView/afterVote/index.vue`, `src/views/businessView/projAfterVote/voteForm.vue`, `src/views/businessView/afterVote/voteFormdetail.vue`, `src/views/businessView/afterVote/voteForm.vue`, `src/views/businessView/afterVote/unVoteForm.vue`, `src/views/businessView/afterVote/freedback.vue`, `src/api/ei-web/afterVote.js`
- `POST /afterVote/afterList` | 接口名：`列表` | 函数：`afterList` | API文件：`src/api/ei-web/afterVote.js:10` | 来源组件：`src/views/businessView/projAfterVote/index.vue`、`src/api/ei-web/afterVote.js`
- `POST /afterVote/addProjAfterVote` | 接口名：`基金-投后表决事项新增、编辑` | 函数：`addProjAfterVote` | API文件：`src/api/ei-web/afterVote.js:41` | 来源组件：`src/views/businessView/projAfterVote/index.vue`、`src/api/ei-web/afterVote.js`
- `GET /afterVote/afterVoteDetail/${id}` | 接口名：`投后表决事项` | 函数：`afterVoteDetail` | API文件：`src/api/ei-web/afterVote.js:61` | 来源组件：`src/views/businessView/projAfterVote/index.vue`、`src/views/businessView/projAfterVote/voteForm.vue`、`src/api/ei-web/afterVote.js`
- `DELETE /afterVote/fundDelete/${id}` | 接口名：`删除` | 函数：`fundDelete` | API文件：`src/api/ei-web/afterVote.js:73` | 来源组件：`src/views/businessView/projAfterVote/index.vue`、`src/api/ei-web/afterVote.js`
- `POST /afterVote/list` | 接口名：`列表` | 函数：`list` | API文件：`src/api/ei-web/afterVote.js:3` | 来源组件：`src/views/businessView/afterVote/index.vue`、`src/api/ei-web/afterVote.js`
- `POST /afterVote/add` | 接口名：`新增` | 函数：`add` | API文件：`src/api/ei-web/afterVote.js:18` | 来源组件：`src/views/businessView/afterVote/index.vue`、`src/api/ei-web/afterVote.js`
- `GET /afterVote/detail/${id}` | 接口名：`获取详情` | 函数：`detail` | API文件：`src/api/ei-web/afterVote.js:48` | 来源组件：`src/views/businessView/afterVote/index.vue`、`src/views/businessView/afterVote/voteFormdetail.vue`、`src/views/businessView/afterVote/voteForm.vue`、`src/views/businessView/afterVote/unVoteForm.vue`、`src/views/businessView/afterVote/freedback.vue`、`src/api/ei-web/afterVote.js`
- `DELETE /afterVote/delete/${id}` | 接口名：`删除` | 函数：`del` | API文件：`src/api/ei-web/afterVote.js:67` | 来源组件：`src/views/businessView/afterVote/index.vue`、`src/api/ei-web/afterVote.js`
- `GET /dispatch/detailByEnts` | 接口名：`获取投资协议数据表_我方投资金额累加_自有投资金额累加` | 函数：`detailByEnts` | API文件：`src/api/ei-web/afterVote.js:88` | 来源组件：`src/views/businessView/afterVote/index.vue`、`src/views/businessView/afterVote/voteFormdetail.vue`、`src/views/businessView/afterVote/voteForm.vue`、`src/views/businessView/afterVote/unVoteForm.vue`、`src/views/businessView/afterVote/freedback.vue`
- `GET /fundMc/projObjectList` | 接口名：`企业获取项目列表` | 函数：`projObjectList` | API文件：`src/api/ei-web/projPart.js:1069` | 来源组件：`src/views/businessView/afterVote/index.vue`
- `GET /fundSeal/page` | 接口名：`用印申请表列表` | 函数：`fundSealPage` | API文件：`src/api/ei-web/afterVote.js:104` | 来源组件：`src/views/businessView/projAfterVote/voteForm.vue`、`src/views/businessView/afterVote/voteFormdetail.vue`、`src/views/businessView/afterVote/voteForm.vue`、`src/views/businessView/afterVote/unVoteForm.vue`、`src/views/businessView/afterVote/freedback.vue`
- `GET /proj/init` | 接口名：`基金投后表决事项` | 函数：`projInitAfter` | API文件：`src/api/ei-web/afterVote.js:119` | 来源组件：`src/views/businessView/projAfterVote/voteForm.vue`、`src/api/ei-web/afterVote.js`
- `POST /back/preProjList` | 接口名：`投前项目列表` | 函数：`preProjList` | API文件：`src/api/project/index.js:11` | 来源组件：`src/views/businessView/projAfterVote/voteForm.vue`
- `GET /proj/listForInvestor?projObject=${projObject}&projId=${projId}` | 接口名：`项目企业维度顶部项目信息列表` | 函数：`projlistForInvestor` | API文件：`src/api/project/index.js:18` | 来源组件：`src/views/businessView/afterVote/voteFormdetail.vue`、`src/views/businessView/afterVote/voteForm.vue`、`src/views/businessView/afterVote/unVoteForm.vue`、`src/views/businessView/afterVote/freedback.vue`
- `GET /proj/initAfter?projId=${id}&projObject=${projObject}&inveId=${inveId}` | 接口名：`投后信息初始化` | 函数：`projInfoAfter` | API文件：`src/api/project/index.js:76` | 来源组件：`src/views/businessView/afterVote/voteFormdetail.vue`、`src/views/businessView/afterVote/voteForm.vue`、`src/views/businessView/afterVote/unVoteForm.vue`、`src/views/businessView/afterVote/freedback.vue`
- `POST /afterFunder/list` | 接口名：`投后出资主体列表` | 函数：`afterFunderlist` | API文件：`src/api/project/index.js:82` | 来源组件：`src/views/businessView/afterVote/voteFormdetail.vue`、`src/views/businessView/afterVote/voteForm.vue`、`src/views/businessView/afterVote/unVoteForm.vue`、`src/views/businessView/afterVote/freedback.vue`
- `POST /meetingDetail/resultFeedBack` | 接口名：`基金投资决策结果反馈` | 函数：`meetingDetailresultFeedBack` | API文件：`src/api/ei-web/projPart.js:237` | 来源组件：`src/views/businessView/afterVote/freedback.vue`
- `POST /afterVote/addAfterVote` | 接口名：`基金-投后表决事项新增、编辑` | 函数：`addAfterVote` | API文件：`src/api/ei-web/afterVote.js:25` | 来源组件：`src/api/ei-web/afterVote.js`
- `POST /afterVote/updateVote` | 接口名：`投后表决流程中修改数据` | 函数：`updateVote` | API文件：`src/api/ei-web/afterVote.js:33` | 来源组件：`src/api/ei-web/afterVote.js`
- `GET /afterVote/fundDetail/${id}` | 接口名：`基金-投后投委会详情` | 函数：`afterDetail` | API文件：`src/api/ei-web/afterVote.js:54` | 来源组件：`src/api/ei-web/afterVote.js`
- `GET /fund/initAfter` | 接口名：`基金投后表决事项` | 函数：`fundInitAfter` | API文件：`src/api/ei-web/afterVote.js:111` | 来源组件：`src/api/ei-web/afterVote.js`

### 我方定期估值
- 组件文件：`src/views/businessView/valuation/valuationPage.vue`, `src/views/businessView/valuation/components/formPage.vue`, `src/api/ei-web/fundDetail.js`
- `GET /projValuation/objectValuationList` | 接口名：`投后列表` | 函数：`objectValuationPage` | API文件：`src/api/ei-web/externalProj.js:132` | 来源组件：`src/views/businessView/valuation/valuationPage.vue`
- `DELETE /projValuation/delete/${id}` | 接口名：`定期估值删除` | 函数：`projValuationDel` | API文件：`src/api/ei-web/externalProj.js:140` | 来源组件：`src/views/businessView/valuation/valuationPage.vue`
- `GET /projValuation/projReceiptQuit/getAfterInitInfo` | 接口名：`内部项目回收款详情` | 函数：`getAfterInitInfo` | API文件：`src/api/ei-web/externalProj.js:154` | 来源组件：`src/views/businessView/valuation/components/formPage.vue`
- `POST /projValuation/add` | 接口名：`新增项目估值接口` | 函数：`projValuationAdd` | API文件：`src/api/ei-web/externalProj.js:161` | 来源组件：`src/views/businessView/valuation/components/formPage.vue`
- `POST /projValuation/update/${pkId}` | 接口名：`修改` | 函数：`projValuationUpdate` | API文件：`src/api/ei-web/externalProj.js:168` | 来源组件：`src/views/businessView/valuation/components/formPage.vue`
- `GET /projValuation/detainfo/${pkId}` | 接口名：`详情` | 函数：`projValuationDetail` | API文件：`src/api/ei-web/externalProj.js:175` | 来源组件：`src/views/businessView/valuation/components/formPage.vue`
- `POST /followupFinancing/followupFinancingList` | 接口名：`获取后续融资列表` | 函数：`followupFinancingfollowupFinancingList` | API文件：`src/api/zijijin/index.js:284` | 来源组件：`src/views/businessView/valuation/components/formPage.vue`
- `GET fundAnalysisReportList` | 接口名：`基金定期报告列表` | 函数：`fundAnalysisReportList` | API文件：`src/api/ei-web/fundDetail.js:161` | 来源组件：`src/api/ei-web/fundDetail.js`

### 定期报告
- 组件文件：`src/views/businessView/report/reportPage.vue`
- `GET /epValueRpt/list` | 接口名：`定期分析报告分页` | 函数：`epValuRptList` | API文件：`src/api/ei-web/externalProj.js:181` | 来源组件：`src/views/businessView/report/reportPage.vue`
- `POST /epValueRpt/add` | 接口名：`保存定期分析报告` | 函数：`saveEpValuRptInfo` | API文件：`src/api/ei-web/externalProj.js:188` | 来源组件：`src/views/businessView/report/reportPage.vue`
- `POST /epValueRpt/delete/${id}` | 接口名：`删除定期分析报告` | 函数：`deleteEpValuRpt` | API文件：`src/api/ei-web/externalProj.js:195` | 来源组件：`src/views/businessView/report/reportPage.vue`

### 项目回收款
- 组件文件：`src/views/businessView/reclaim/reclaimPage.vue`, `src/views/businessView/reclaim/components/formPage.vue`
- `POST /projReceiptQuit/projRecoveryList` | 接口名：`退出执行列表` | 函数：`projRecoveryList` | API文件：`src/api/ei-web/externalProj.js:91` | 来源组件：`src/views/businessView/reclaim/reclaimPage.vue`
- `GET /projReceiptQuit/delete/${id}` | 接口名：`根据url的id来删除退出执行详细信息` | 函数：`delProjRecovery` | API文件：`src/api/ei-web/externalProj.js:111` | 来源组件：`src/views/businessView/reclaim/reclaimPage.vue`
- `GET /projReceiptQuit/sumAmount` | 接口名：`金额合计` | 函数：`sumAmount` | API文件：`src/api/ei-web/externalProj.js:118` | 来源组件：`src/views/businessView/reclaim/reclaimPage.vue`
- `POST /back/preProjList` | 接口名：`投前项目列表` | 函数：`preProjList` | API文件：`src/api/project/index.js:11` | 来源组件：`src/views/businessView/reclaim/reclaimPage.vue`、`src/views/businessView/reclaim/components/formPage.vue`
- `GET payment/getSumActualAmount` | 接口名：`我方本期实缴金额合计` | 函数：`getSumActualAmount` | API文件：`src/api/ei-web/externalProj.js:84` | 来源组件：`src/views/businessView/reclaim/components/formPage.vue`
- `POST /projReceiptQuit/addProjRecovery` | 接口名：`外部新增项目回收款` | 函数：`addProjRecovery` | API文件：`src/api/ei-web/externalProj.js:98` | 来源组件：`src/views/businessView/reclaim/components/formPage.vue`
- `GET /projReceiptQuit/getProjRecoveryDetail/${id}` | 接口名：`外部项目回收款详情` | 函数：`getProjRecoveryDetail` | API文件：`src/api/ei-web/externalProj.js:105` | 来源组件：`src/views/businessView/reclaim/components/formPage.vue`

### 人才引进情况
- 组件文件：`src/views/businessView/attract/index.vue`, `src/api/ei-web/common.js`
- `POST /person/list` | 接口名：`人才引进数据表列表` | 函数：`personList` | API文件：`src/api/ei-web/reinvestment.js:75` | 来源组件：`src/views/businessView/attract/index.vue`
- `POST /person/add` | 接口名：`新增人才引进数据表` | 函数：`personAdd` | API文件：`src/api/ei-web/reinvestment.js:82` | 来源组件：`src/views/businessView/attract/index.vue`
- `DELETE /person/delete/${id}` | 接口名：`删除人才引进数据表` | 函数：`personDel` | API文件：`src/api/ei-web/reinvestment.js:89` | 来源组件：`src/views/businessView/attract/index.vue`
- `POST /back/preProjList` | 接口名：`投前项目列表` | 函数：`preProjList` | API文件：`src/api/project/index.js:11` | 来源组件：`src/views/businessView/attract/index.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 盈利预测
- 组件文件：`src/views/businessView/postInvestmentResearch/index.vue`, `src/views/businessView/postInvestmentResearch/components/beforeInve.vue`, `src/views/businessView/postInvestmentResearch/components/update.vue`
- `GET /projAfterResearch/list` | 接口名：`盈利预测列表` | 函数：`projAfterResearchList` | API文件：`src/api/ei-web/projPart.js:927` | 来源组件：`src/views/businessView/postInvestmentResearch/index.vue`
- `DELETE /projAfterResearch/delete?id=${id}` | 接口名：`删除盈利预测列表盈利预测` | 函数：`deleteProjAfterResearch` | API文件：`src/api/ei-web/projPart.js:953` | 来源组件：`src/views/businessView/postInvestmentResearch/index.vue`
- `GET /projAfterResearch/check/${enteId}` | 接口名：`根据企业id判断是否存在预测信息` | 函数：`projAfterResearchCheck` | API文件：`src/api/ei-web/projPart.js:968` | 来源组件：`src/views/businessView/postInvestmentResearch/index.vue`
- `POST /projAfterResearch/add` | 接口名：`新增盈利预测列表盈利预测` | 函数：`addProjAfterResearch` | API文件：`src/api/ei-web/projPart.js:936` | 来源组件：`src/views/businessView/postInvestmentResearch/components/beforeInve.vue`、`src/views/businessView/postInvestmentResearch/components/update.vue`
- `POST /projAfterResearch/update` | 接口名：`修改盈利预测列表盈利预测` | 函数：`updateProjAfterResearch` | API文件：`src/api/ei-web/projPart.js:945` | 来源组件：`src/views/businessView/postInvestmentResearch/components/beforeInve.vue`、`src/views/businessView/postInvestmentResearch/components/update.vue`
- `GET /projAfterResearch/detail/${id}` | 接口名：`获取盈利预测列表盈利预测详情` | 函数：`detailProjAfterResearch` | API文件：`src/api/ei-web/projPart.js:960` | 来源组件：`src/views/businessView/postInvestmentResearch/components/beforeInve.vue`、`src/views/businessView/postInvestmentResearch/components/update.vue`
- `GET /projAfterBusinessIndicators/list` | 接口名：`投后调研-经营指标信息列表` | 函数：`projAfterBusinessIndicators` | API文件：`src/api/ei-web/projPart.js:991` | 来源组件：`src/views/businessView/postInvestmentResearch/components/beforeInve.vue`
- `GET /projAfterResearch/forecast/${enteId}` | 接口名：`获取项目预测信息` | 函数：`projAfterResearchForecast` | API文件：`src/api/ei-web/projPart.js:976` | 来源组件：`src/views/businessView/postInvestmentResearch/components/update.vue`

### 投后管理报告
- 组件文件：`src/views/businessView/afterInvestment/index.vue`, `src/views/businessView/afterInvestment/voteForm.vue`, `src/api/ei-web/afterReport.js`
- `POST /afterReport/list` | 接口名：`投后管理报告列表` | 函数：`afterReportList` | API文件：`src/api/ei-web/afterReport.js:22` | 来源组件：`src/views/businessView/afterInvestment/index.vue`、`src/api/ei-web/afterReport.js`
- `POST /afterReport/add` | 接口名：`新增投后管理报告` | 函数：`afterReportAdd` | API文件：`src/api/ei-web/afterReport.js:48` | 来源组件：`src/views/businessView/afterInvestment/index.vue`、`src/api/ei-web/afterReport.js`
- `GET /afterReport/sendNotice?id=${id}` | 接口名：`投后报告上次终版报告后发送知会` | 函数：`sendNotice` | API文件：`src/api/ei-web/afterReport.js:55` | 来源组件：`src/views/businessView/afterInvestment/index.vue`、`src/api/ei-web/afterReport.js`
- `GET /afterReport/exportCompanyReport` | 接口名：`导出企业投后管理报告` | 函数：`afterReportExportCompanyReport` | API文件：`src/api/ei-web/afterReport.js:62` | 来源组件：`src/views/businessView/afterInvestment/index.vue`、`src/api/ei-web/afterReport.js`
- `DELETE /afterReport/delete/${id}` | 接口名：`删除投后管理报告` | 函数：`afterReportDelete` | API文件：`src/api/ei-web/afterReport.js:72` | 来源组件：`src/views/businessView/afterInvestment/index.vue`、`src/api/ei-web/afterReport.js`
- `GET /afterReport/detail/${id}` | 接口名：`获取投后管理报告详情` | 函数：`afterReportDetail` | API文件：`src/api/ei-web/afterReport.js:39` | 来源组件：`src/views/businessView/afterInvestment/voteForm.vue`、`src/api/ei-web/afterReport.js`
- `GET /afterReport/generateCompany` | 接口名：`根据企业id  生成企业投后报告数据` | 函数：`afterReportGenerateCompany` | API文件：`src/api/ei-web/afterReport.js:81` | 来源组件：`src/views/businessView/afterInvestment/voteForm.vue`、`src/api/ei-web/afterReport.js`
- `POST /back/preProjList` | 接口名：`投前项目列表` | 函数：`preProjList` | API文件：`src/api/project/index.js:11` | 来源组件：`src/views/businessView/afterInvestment/voteForm.vue`
- `GET /afterReport/generateFund/${id}` | 接口名：`根据基金id获取基金投后报告` | 函数：`afterReportGenerateFund` | API文件：`src/api/ei-web/afterReport.js:31` | 来源组件：`src/api/ei-web/afterReport.js`

### 协议执行情况
- 组件文件：`src/views/businessView/projInveSituation/index.vue`, `src/views/businessView/projInveSituation/voteForm.vue`
- `GET /contractOther/afterlist` | 接口名：`投资协议执行情况 -列表` | 函数：`contractOtherAfterlist` | API文件：`src/api/ei-web/inveSituation.js:13` | 来源组件：`src/views/businessView/projInveSituation/index.vue`
- `POST /contractOther/add` | 接口名：`新增协议关键条款及协议执行情况` | 函数：`contractOtherAdd` | API文件：`src/api/ei-web/inveSituation.js:21` | 来源组件：`src/views/businessView/projInveSituation/index.vue`
- `DELETE /contractOther/delete/${id}` | 接口名：`删除协议关键条款` | 函数：`contractOtherDel` | API文件：`src/api/ei-web/inveSituation.js:38` | 来源组件：`src/views/businessView/projInveSituation/index.vue`
- `GET /contractOther/detail/${id}` | 接口名：`获取详情` | 函数：`contractOtherDetail` | API文件：`src/api/ei-web/inveSituation.js:44` | 来源组件：`src/views/businessView/projInveSituation/voteForm.vue`
- `POST /contractOther/check` | 接口名：`检查出资人是否存在` | 函数：`contractOtherCheck` | API文件：`src/api/ei-web/inveSituation.js:51` | 来源组件：`src/views/businessView/projInveSituation/voteForm.vue`
- `GET /contractFile/listAggree` | 接口名：`投资协议数据表列表` | 函数：`contractFilelistAggree` | API文件：`src/api/ei-web/projPart.js:823` | 来源组件：`src/views/businessView/projInveSituation/voteForm.vue`
- `GET /contractFile/afterDetail/${id}` | 接口名：`获取项目合同文件信息详情` | 函数：`contractFileAfterDetail` | API文件：`src/api/ei-web/projPart.js:865` | 来源组件：`src/views/businessView/projInveSituation/voteForm.vue`

### 文件库
- 未在对应组件文件中识别到直接 import 的 `@/api` 接口。

# 基金管理（子基金详情接口清单）

## 说明
- 页面入口来自 src/router 中的 /tzzjjDetail 路由，实际页面为 src/views/fundPlat/tzzjjDetail/index.vue。
- 一级模块固定归到基金管理；二级模块使用页面 Title/value-title 或 modalTitle 定位出的业务标题。
- 接口匹配仍以前端 @/api URL 能否在后端 controller 中找到为准，匹配不到后端的接口不输出。

## 入口文件
- `src/router/index.js`
- `src/views/fundPlat/tzzjjDetail/index.vue`

## 模块接口

### 基本信息
- 组件文件：`src/views/fundPlat/zijijin/tzzjj/list/component/View.vue`, `src/views/fundPlat/zijijin/tzzjj/list/component/Modify.vue`, `src/api/ei-web/common.js`, `src/api/ei-web/fundDetail.js`, `src/api/ei-web/projPart.js`, `src/api/mujijin/index.js`, `src/api/project/index.js`, `src/api/zijijin/index.js`
- `POST /fundInfo/subList` | 接口名：`子基金列表` | 函数：`fundInfoSubList` | API文件：`src/api/zijijin/index.js:11` | 来源组件：`src/views/fundPlat/zijijin/tzzjj/list/component/Modify.vue`、`src/api/zijijin/index.js`
- `POST /fundInfo/list` | 接口名：`基金信息列表` | 函数：`fundInfoList` | API文件：`src/api/mujijin/index.js:12` | 来源组件：`src/views/fundPlat/zijijin/tzzjj/list/component/Modify.vue`、`src/api/mujijin/index.js`
- `POST ${api.urlApi}BPI/FUND/saveEntBaseInfo` | 接口名：`保存企业详细信息` | 函数：`saveEntBaseInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:339` | 来源组件：`src/views/fundPlat/zijijin/tzzjj/list/component/Modify.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `GET /entBaseInfo/entInfoByEntId/${enteId}` | 接口名：`获取企业基本信息` | 函数：`entInfoByEntId` | API文件：`src/api/ei-web/fundDetail.js:300` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /fundInfo/cashRegister/${id}` | 接口名：`获取基金现金流登记详细信息` | 函数：`fundInfocashRegister` | API文件：`src/api/ei-web/projPart.js:145` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /fundInfo/saveCashRegister` | 接口名：`基金现金流登记保存` | 函数：`fundInfosaveCashRegister` | API文件：`src/api/ei-web/projPart.js:1763` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /fundInfo/allFundList` | 接口名：`基金信息列表` | 函数：`allFundList` | API文件：`src/api/mujijin/index.js:21` | 来源组件：`src/api/mujijin/index.js`
- `POST fundInfo/cashRegisterList` | 接口名：`基金现金流登记列表` | 函数：`fundInfocashRegisterList` | API文件：`src/api/mujijin/index.js:28` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/add` | 接口名：`新增基金信息` | 函数：`fundInfoSave` | API文件：`src/api/mujijin/index.js:71` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/addSubFund` | 接口名：`修改专项子基金` | 函数：`addSubFund` | API文件：`src/api/mujijin/index.js:79` | 来源组件：`src/api/mujijin/index.js`
- `GET /fundInfo/detail?fundId=${id}` | 接口名：`获取基金信息详情` | 函数：`fundInfoDetail` | API文件：`src/api/mujijin/index.js:87` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/updateStatus` | 接口名：`更新基金状态` | 函数：`fundInfoupdateStatus` | API文件：`src/api/mujijin/index.js:102` | 来源组件：`src/api/mujijin/index.js`
- `GET fundInfo/getHeadInfo/${id}` | 接口名：`获取基金头部信息` | 函数：`fundHeadInfo` | API文件：`src/api/mujijin/index.js:303` | 来源组件：`src/api/mujijin/index.js`
- `DELETE /fundInfo/deleteInfo/${fundId}` | 接口名：`删除基金` | 函数：`fundDelete` | API文件：`src/api/project/index.js:262` | 来源组件：`src/api/project/index.js`
- `GET /fundInfo/subDetail` | 接口名：`获取基金信息详情` | 函数：`childFundDetail` | API文件：`src/api/zijijin/index.js:37` | 来源组件：`src/api/zijijin/index.js`

### 关键人士锁定
- 组件文件：`src/views/fundPlat/zijijin/tzzjj/list/component/View.vue`, `src/views/fundPlat/zijijin/tzzjj/list/component/Modify.vue`, `src/api/jincai/apiServer.js`
- `POST ${api.urlApi}lock/saveLockInfo` | 接口名：`保存基金幕资明细信息` | 函数：`saveLockInfo` | API文件：`src/api/jincai/apiServer.js:1221` | 来源组件：`src/api/jincai/apiServer.js`
- `GET ${api.urlApi}lock/getLockList?fundId=${params.fundId}&pageSize=${params.pageSize}&currPage=${params.currPage}` | 接口名：`关键人事锁定` | 函数：`getLockList` | API文件：`src/api/jincai/apiServer.js:1229` | 来源组件：`src/api/jincai/apiServer.js`
- `GET ${api.urlApi}lock/lockInfoDetail?fundId=${params.fundId}` | 接口名：`详情` | 函数：`lockInfoDetail` | API文件：`src/api/jincai/apiServer.js:1237` | 来源组件：`src/api/jincai/apiServer.js`

### 管理人信息
- 组件文件：`src/views/fundPlat/zijijin/tzzjj/list/component/View.vue`, `src/views/fundPlat/zijijin/tzzjj/list/component/Modify.vue`, `src/api/ei-web/McInfo.js`, `src/api/ei-web/common.js`, `src/api/ei-web/fundDetail.js`, `src/api/ei-web/projPart.js`, `src/api/jincai/apiServer.js`
- `POST /fundMcInfo/add` | 接口名：`基金管理人新增` | 函数：`fundMcInfoAdd` | API文件：`src/api/ei-web/McInfo.js:4` | 来源组件：`src/api/ei-web/McInfo.js`
- `POST /fundMc/check` | 接口名：`检查管理人人是否存在` | 函数：`fundMcCheck` | API文件：`src/api/ei-web/McInfo.js:11` | 来源组件：`src/api/ei-web/McInfo.js`
- `POST /fundMcInfoList` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/ei-web/McInfo.js:20` | 来源组件：`src/api/ei-web/McInfo.js`
- `POST /fundMcInfo/update` | 接口名：`基金管理人编辑` | 函数：`fundMcInfoUpdate` | API文件：`src/api/ei-web/McInfo.js:43` | 来源组件：`src/api/ei-web/McInfo.js`
- `GET /fundMcInfo/detail` | 接口名：`基金管理人详情` | 函数：`fundMcInfoDetail` | API文件：`src/api/ei-web/McInfo.js:52` | 来源组件：`src/api/ei-web/McInfo.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `POST /manageTeam/list` | 接口名：`列表` | 函数：`manageList` | API文件：`src/api/ei-web/fundDetail.js:368` | 来源组件：`src/api/ei-web/fundDetail.js`
- `POST /manageTeam/add` | 接口名：`新增` | 函数：`manageAdd` | API文件：`src/api/ei-web/fundDetail.js:376` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /manageTeam/detail/${id}` | 接口名：`获取详情` | 函数：`manageDetail` | API文件：`src/api/ei-web/fundDetail.js:384` | 来源组件：`src/api/ei-web/fundDetail.js`
- `DELETE /manageTeam/delete/${id}` | 接口名：`删除` | 函数：`manageDelete` | API文件：`src/api/ei-web/fundDetail.js:391` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /fundMc/projObjectList` | 接口名：`企业获取项目列表` | 函数：`projObjectList` | API文件：`src/api/ei-web/projPart.js:1069` | 来源组件：`src/api/ei-web/projPart.js`
- `GET ${api.urlApi}fundMcInfoList?pageSize=${
        params.pageSize ? params.pageSize : '10'
      }&currPage=${params.currPage ? params.currPage : '1'}&mcName=${
        params.mcName ? params.mcName : ''
      }&type=${params.type ? params.type : ''}` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/jincai/apiServer.js:213` | 来源组件：`src/api/jincai/apiServer.js`

### 基金投决会
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/lixiang/index.vue`, `src/views/fundPlat/tzzjjDetail/components/lixiang/View.vue`, `src/views/fundPlat/tzzjjDetail/components/lixiang/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/lixiang/print.vue`, `src/api/ei-web/projPart.js`, `src/api/ei-web/surveyPlan.js`, `src/api/zijijin/index.js`
- `POST /meetingDetail/addInveMeeting` | 接口名：`保存投委会` | 函数：`meetingDetailaddInveMeeting` | API文件：`src/api/ei-web/projPart.js:1281` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /surveyPlan/list` | 接口名：`项目尽调列表` | 函数：`list` | API文件：`src/api/ei-web/surveyPlan.js:3` | 来源组件：`src/api/ei-web/surveyPlan.js`
- `GET /surveyPlan/detail/${id}` | 接口名：`获取项目尽调详情` | 函数：`detail` | API文件：`src/api/ei-web/surveyPlan.js:11` | 来源组件：`src/api/ei-web/surveyPlan.js`
- `POST /surveyPlan/add` | 接口名：`项目尽调新增` | 函数：`add` | API文件：`src/api/ei-web/surveyPlan.js:18` | 来源组件：`src/api/ei-web/surveyPlan.js`
- `DELETE /surveyPlan/delete/${id}` | 接口名：`项目尽调删除` | 函数：`del` | API文件：`src/api/ei-web/surveyPlan.js:26` | 来源组件：`src/api/ei-web/surveyPlan.js`
- `POST /meetingDetail/inveMeetinglist` | 接口名：`投委会列表` | 函数：`meetingDetailinveMeetinglist` | API文件：`src/api/zijijin/index.js:249` | 来源组件：`src/api/zijijin/index.js`

### 决策
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/lixiang/index.vue`, `src/views/fundPlat/tzzjjDetail/components/lixiang/View.vue`, `src/views/fundPlat/tzzjjDetail/components/lixiang/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/lixiang/print.vue`, `src/api/ei-web/externalProj.js`, `src/api/ei-web/projPart.js`
- `POST /projDecision/list` | 接口名：`投资信息列表` | 函数：`decisionList` | API文件：`src/api/ei-web/externalProj.js:51` | 来源组件：`src/api/ei-web/externalProj.js`
- `POST /projDecision/add` | 接口名：`新增决策表` | 函数：`decisionAdd` | API文件：`src/api/ei-web/externalProj.js:58` | 来源组件：`src/api/ei-web/externalProj.js`
- `GET /projDecision/detail/${id}` | 接口名：`获取决策表详情` | 函数：`decisionDetail` | API文件：`src/api/ei-web/externalProj.js:65` | 来源组件：`src/api/ei-web/externalProj.js`
- `DELETE /projDecision/delete/${id}` | 接口名：`删除决策表` | 函数：`decisionDelete` | API文件：`src/api/ei-web/externalProj.js:71` | 来源组件：`src/api/ei-web/externalProj.js`
- `GET /projDecision/sumInvestAmount` | 接口名：`累计已投金额` | 函数：`sumInvestAmount` | API文件：`src/api/ei-web/externalProj.js:77` | 来源组件：`src/api/ei-web/externalProj.js`
- `GET /surveyPlan/member/${id}` | 接口名：`项目尽调列表` | 函数：`surveyPlanmember` | API文件：`src/api/ei-web/projPart.js:1133` | 来源组件：`src/api/ei-web/projPart.js`

### 投票
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/lixiang/index.vue`, `src/views/fundPlat/tzzjjDetail/components/lixiang/View.vue`, `src/views/fundPlat/tzzjjDetail/components/lixiang/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/lixiang/print.vue`, `src/api/ei-web/common.js`, `src/api/ei-web/investMeeting.js`, `src/api/jincai/fundPlat/apiServer.js`
- `GET /commTvoteMag/detailsList?id=${params.id}&subjType=${params.subjType}&processInstId=${params.processInstId}` | 接口名：`投票详情(多轮投票详情)` | 函数：`commTvoteMagDetails` | API文件：`src/api/ei-web/common.js:86` | 来源组件：`src/api/ei-web/common.js`
- `POST /commTvoteMag/add` | 接口名：`投委会投票人员新增` | 函数：`commTvoteMagAdd` | API文件：`src/api/ei-web/common.js:94` | 来源组件：`src/api/ei-web/common.js`
- `GET /commTvoteMag/details` | 接口名：`投票详情` | 函数：`investList` | API文件：`src/api/ei-web/investMeeting.js:85` | 来源组件：`src/api/ei-web/investMeeting.js`
- `POST /commTvoteMag/update` | 接口名：`人员投票汇总投票结果` | 函数：`investSumUpd` | API文件：`src/api/ei-web/investMeeting.js:97` | 来源组件：`src/api/ei-web/investMeeting.js`
- `GET ${api.urlApi}fundShare/startWork?pqId=${params.pqId}&fundId=${params.fundId
      }&projId=${params.projId}&investorId=${params.investorId}&currId=${params.currId
      }&isProj=${params.isProj}` | 接口名：`财务发起流程` | 函数：`fundShareInfoStartWork` | API文件：`src/api/jincai/fundPlat/apiServer.js:816` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `GET ${api.urlApi}paymentRequest/getProjInfo?projId=${params.projId}` | 接口名：`投管流程出资-带出初始值` | 函数：`paymentRequestGetProjInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:1478` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `GET ${api.urlApi}xjl/check/${params.projId}` | 接口名：`投管流程出资-查看列表是否有审核中的数据` | 函数：`xjlCheck` | API文件：`src/api/jincai/fundPlat/apiServer.js:1804` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`

### 基金立项
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/lixiang/index.vue`, `src/views/fundPlat/tzzjjDetail/components/lixiang/View.vue`, `src/views/fundPlat/tzzjjDetail/components/lixiang/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/lixiang/print.vue`, `src/api/jincai/apiServer.js`, `src/api/zijijin/index.js`
- `GET /projAppInfo/detail/${id}` | 接口名：`获取项目立项信息详情` | 函数：`projAppInfoDetail` | API文件：`src/api/zijijin/index.js:106` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/lixiang/View.vue`、`src/views/fundPlat/tzzjjDetail/components/lixiang/Modify.vue`
- `POST /projAppInfo/add` | 接口名：`新增项目立项信息` | 函数：`projAppInfoSave` | API文件：`src/api/zijijin/index.js:97` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/lixiang/Modify.vue`
- `GET /commTvoteMag/detailsList?id=${params.id}&subjType=${params.subjType}&processInstId=${params.processInstId}` | 接口名：`投票详情(多轮投票详情)` | 函数：`commTvoteMagDetails` | API文件：`src/api/ei-web/common.js:86` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/lixiang/print.vue`
- `POST ${api.urlApi}paymentRequest/add` | 接口名：`新增投资款拨付` | 函数：`paymentRequestAdd` | API文件：`src/api/jincai/apiServer.js:808` | 来源组件：`src/api/jincai/apiServer.js`
- `GET ${api.urlApi}paymentRequest/addInfo?projId=${params.projId}&inveId=${params.inveId}` | 接口名：`新增投资款拨付带出初始值` | 函数：`paymentRequestAddInfo` | API文件：`src/api/jincai/apiServer.js:824` | 来源组件：`src/api/jincai/apiServer.js`
- `POST ${api.urlApi}paymentRequest/update/${params.pqId}` | 接口名：`修改` | 函数：`paymentRequestUpdate` | API文件：`src/api/jincai/apiServer.js:832` | 来源组件：`src/api/jincai/apiServer.js`
- `POST /threeMeeting/list` | 接口名：`投资基金三会事项信息/重大事项列表` | 函数：`threeMeetingList` | API文件：`src/api/zijijin/index.js:593` | 来源组件：`src/api/zijijin/index.js`
- `POST threeMeeting/add` | 接口名：`新增投资基金三会事项信息/重大事项` | 函数：`threeMeetingSave` | API文件：`src/api/zijijin/index.js:602` | 来源组件：`src/api/zijijin/index.js`
- `DELETE /threeMeeting/delete/${id}` | 接口名：`删除投资基金三会事项信息/重大事项` | 函数：`threeMeetingDelete` | API文件：`src/api/zijijin/index.js:611` | 来源组件：`src/api/zijijin/index.js`
- `GET /threeMeeting/detail/${id}` | 接口名：`获取投资基金三会事项信息/重大事项详情` | 函数：`threeMeetingDetail` | API文件：`src/api/zijijin/index.js:619` | 来源组件：`src/api/zijijin/index.js`
- `POST threeMeeting/threeMeetingQuery` | 接口名：`重大事项投资子基金综合查询` | 函数：`threeMeetingQuery` | API文件：`src/api/zijijin/index.js:697` | 来源组件：`src/api/zijijin/index.js`
- `POST threeMeeting/threeMeetingQueryExport` | 接口名：`重大事项投资子基金综合查询导出` | 函数：`threeMeetingQueryExport` | API文件：`src/api/zijijin/index.js:706` | 来源组件：`src/api/zijijin/index.js`

### 基金尽调
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/jindiao/index.vue`, `src/views/fundPlat/tzzjjDetail/components/jindiao/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/jindiao/View.vue`, `src/api/ei-web/common.js`, `src/api/ei-web/projPart.js`
- `POST /duediligencerpt/list` | 接口名：`尽职调查报告列表` | 函数：`duediligencerptList` | API文件：`src/api/zijijin/index.js:114` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/jindiao/index.vue`
- `DELETE /duediligencerpt/delete/${id}` | 接口名：`删除尽职调查报告` | 函数：`duediligencerptDelete` | API文件：`src/api/zijijin/index.js:372` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/jindiao/index.vue`
- `POST /duediligencerpt/add` | 接口名：`新增尽职调查报告` | 函数：`duediligencerptSave` | API文件：`src/api/zijijin/index.js:355` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/jindiao/Modify.vue`
- `GET /duediligencerpt/detail/${id}` | 接口名：`获取尽职调查报告详情` | 函数：`duediligencerptDetail` | API文件：`src/api/zijijin/index.js:364` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/jindiao/Modify.vue`、`src/views/fundPlat/tzzjjDetail/components/jindiao/View.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `POST /paymentRequest/saveInveMoney` | 接口名：`项目投管-新增出资` | 函数：`saveInveMoney` | API文件：`src/api/ei-web/projPart.js:353` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /paymentRequest/delete?ids=${query}` | 接口名：`基金出资删除` | 函数：`deleteInveMoney` | API文件：`src/api/ei-web/projPart.js:362` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /paymentRequest/detaiInfo/${query}` | 接口名：`查询投资款拨付记录详情` | 函数：`detaiInfoInveMoney` | API文件：`src/api/ei-web/projPart.js:370` | 来源组件：`src/api/ei-web/projPart.js`

### 投资决策
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/tzjc/index.vue`, `src/views/fundPlat/tzzjjDetail/components/tzjc/View.vue`, `src/views/fundPlat/tzzjjDetail/components/tzjc/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/tzjc/print.vue`, `src/api/ei-web/common.js`, `src/api/eid-web/request.js`, `src/api/jincai/apiServer.js`, `src/api/jincai/fundPlat/apiServer.js`
- `GET /projAppInfo/detail/${id}` | 接口名：`获取项目立项信息详情` | 函数：`projAppInfoDetail` | API文件：`src/api/zijijin/index.js:106` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tzjc/View.vue`、`src/views/fundPlat/tzzjjDetail/components/tzjc/Modify.vue`
- `GET /projDecision/detail/${id}` | 接口名：`获取决策表详情` | 函数：`projDecisionDetail` | API文件：`src/api/zijijin/index.js:502` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tzjc/View.vue`、`src/views/fundPlat/tzzjjDetail/components/tzjc/Modify.vue`
- `POST projDecision/add` | 接口名：`新增决策表` | 函数：`projDecisionSave` | API文件：`src/api/zijijin/index.js:493` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tzjc/Modify.vue`
- `GET /commTvoteMag/detailsList?id=${params.id}&subjType=${params.subjType}&processInstId=${params.processInstId}` | 接口名：`投票详情(多轮投票详情)` | 函数：`commTvoteMagDetails` | API文件：`src/api/ei-web/common.js:86` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tzjc/print.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `GET /report/getReportList` | 接口名：`基金定期报告列表` | 函数：`getReportList` | API文件：`src/api/eid-web/request.js:362` | 来源组件：`src/api/eid-web/request.js`
- `POST /fundAnalysisReport/save` | 接口名：`基金分析报告新增` | 函数：`fundAnalysisReportSave` | API文件：`src/api/eid-web/request.js:370` | 来源组件：`src/api/eid-web/request.js`
- `GET /getReportDetail/${params.id}` | 接口名：`基金分析报告详细信息` | 函数：`getReportDetail` | API文件：`src/api/eid-web/request.js:378` | 来源组件：`src/api/eid-web/request.js`
- `GET /fundAnalysisReport/delete/${params.id}` | 接口名：`删除` | 函数：`fundAnalysisReportDel` | API文件：`src/api/eid-web/request.js:386` | 来源组件：`src/api/eid-web/request.js`
- `POST ${api.urlApi}fundAnalysisReport/update/${params.rptId}` | 接口名：`基金分析报告修改` | 函数：`fundAnalysisReportUpdate` | API文件：`src/api/jincai/apiServer.js:70` | 来源组件：`src/api/jincai/apiServer.js`
- `POST ${api.urlApi}fundAnalysisReport/add` | 接口名：`基金分析报告新增` | 函数：`fundAnalysisReport` | API文件：`src/api/jincai/apiServer.js:476` | 来源组件：`src/api/jincai/apiServer.js`
- `GET ${api.urlApi}selectfundQuitApplyList?pageSize=${params.pageSize ? params.pageSize : 10
      }&currPage=${params.currPage ? params.currPage : 1}&projId=${params.projId
      }&status=${params.status ? params.status : ''}` | 接口名：`分页查询退出決策` | 函数：`selectfundQuitApplyList` | API文件：`src/api/jincai/fundPlat/apiServer.js:507` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST ${api.urlApi}addfundQuitApplyList` | 接口名：`新增退出決策` | 函数：`addfundQuitApplyList` | API文件：`src/api/jincai/fundPlat/apiServer.js:517` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST ${api.urlApi}updatefundQuitApplyList` | 接口名：`修改退出決策` | 函数：`updatefundQuitApplyList` | API文件：`src/api/jincai/fundPlat/apiServer.js:533` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `GET ${api.urlApi}selectfundQuitApplyDetail?appId=${params.appId}` | 接口名：`获取退出決策详情` | 函数：`selectfundQuitApplyDetail` | API文件：`src/api/jincai/fundPlat/apiServer.js:594` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`

### 协议列表
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/xylb/index.vue`, `src/views/fundPlat/tzzjjDetail/components/xylb/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/xylb/View.vue`, `src/views/fundPlat/tzzjjDetail/components/xylb/print.vue`, `src/api/ei-web/common.js`, `src/api/ei-web/fundDetail.js`
- `POST /contractFile/list` | 接口名：`项目合同文件信息列表` | 函数：`contractFileList` | API文件：`src/api/zijijin/index.js:518` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/xylb/index.vue`
- `DELETE /contractFile/delete/${id}` | 接口名：`删除项目合同文件信息` | 函数：`contractFileDelete` | API文件：`src/api/zijijin/index.js:536` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/xylb/index.vue`
- `GET /contractFile/detail/${id}` | 接口名：`获取项目合同文件信息详情` | 函数：`contractFileDetail` | API文件：`src/api/zijijin/index.js:544` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/xylb/Modify.vue`、`src/views/fundPlat/tzzjjDetail/components/xylb/View.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `POST /threeMeeting/updateFlow` | 接口名：`流程中更新` | 函数：`threeMeetingUpdateFlow` | API文件：`src/api/ei-web/common.js:126` | 来源组件：`src/api/ei-web/common.js`
- `GET fundAnalysisReportList` | 接口名：`基金定期报告列表` | 函数：`fundAnalysisReportList` | API文件：`src/api/ei-web/fundDetail.js:161` | 来源组件：`src/api/ei-web/fundDetail.js`

### 投资资金支付
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/tzzjzf/index.vue`, `src/views/fundPlat/tzzjjDetail/components/tzzjzf/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/tzzjzf/View.vue`, `src/views/fundPlat/tzzjjDetail/components/tzzjzf/print.vue`
- `POST /payment/list` | 接口名：`投资支付表（四合一）列表` | 函数：`paymentList` | API文件：`src/api/zijijin/index.js:552` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tzzjzf/index.vue`、`src/views/fundPlat/tzzjjDetail/components/tzzjzf/Modify.vue`
- `DELETE /payment/delete/${id}` | 接口名：`删除投资支付表（四合一）` | 函数：`paymentDelete` | API文件：`src/api/zijijin/index.js:570` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tzzjzf/index.vue`
- `GET /payment/detail/${id}` | 接口名：`获取投资支付表（四合一）详情` | 函数：`paymentDetail` | API文件：`src/api/zijijin/index.js:578` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tzzjzf/Modify.vue`、`src/views/fundPlat/tzzjjDetail/components/tzzjzf/View.vue`

### 重大事项
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/zdsx/index.vue`, `src/views/fundPlat/tzzjjDetail/components/zdsx/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/zdsx/View.vue`, `src/views/fundPlat/tzzjjDetail/components/zdsx/print.vue`
- `POST /threeMeeting/list` | 接口名：`投资基金三会事项信息/重大事项列表` | 函数：`threeMeetingList` | API文件：`src/api/zijijin/index.js:593` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/zdsx/index.vue`
- `DELETE /threeMeeting/delete/${id}` | 接口名：`删除投资基金三会事项信息/重大事项` | 函数：`threeMeetingDelete` | API文件：`src/api/zijijin/index.js:611` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/zdsx/index.vue`
- `POST threeMeeting/add` | 接口名：`新增投资基金三会事项信息/重大事项` | 函数：`threeMeetingSave` | API文件：`src/api/zijijin/index.js:602` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/zdsx/Modify.vue`
- `GET /threeMeeting/detail/${id}` | 接口名：`获取投资基金三会事项信息/重大事项详情` | 函数：`threeMeetingDetail` | API文件：`src/api/zijijin/index.js:619` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/zdsx/Modify.vue`、`src/views/fundPlat/tzzjjDetail/components/zdsx/View.vue`

### 定期报告
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/dqbg/index.vue`, `src/views/fundPlat/tzzjjDetail/components/dqbg/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/dqbg/View.vue`, `src/api/ei-web/common.js`
- `GET /epValueRpt/list` | 接口名：`定期分析报告分页` | 函数：`epValueRptList` | API文件：`src/api/mujijin/index.js:270` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/dqbg/index.vue`
- `POST /epValueRpt/delete/${id}` | 接口名：`删除定期分析报告` | 函数：`epValueRptDelete` | API文件：`src/api/mujijin/index.js:288` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/dqbg/index.vue`
- `POST /epValueRpt/add` | 接口名：`保存定期分析报告` | 函数：`epValueRptSave` | API文件：`src/api/mujijin/index.js:279` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/dqbg/Modify.vue`
- `GET epValueRpt/detail/${id}` | 接口名：`定期分析报告详细信息` | 函数：`epValueRptDetail` | API文件：`src/api/mujijin/index.js:296` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/dqbg/Modify.vue`、`src/views/fundPlat/tzzjjDetail/components/dqbg/View.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 退出记录
- 组件文件：`src/views/fundPlat/tzzjjDetail/components/tcjl/index.vue`, `src/views/fundPlat/tzzjjDetail/components/tcjl/Modify.vue`, `src/views/fundPlat/tzzjjDetail/components/tcjl/View.vue`
- `POST /quitApply/list` | 接口名：`项目退出申请列表` | 函数：`quitApplyList` | API文件：`src/api/zijijin/index.js:627` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tcjl/index.vue`
- `DELETE /quitApply/delete/${id}` | 接口名：`删除项目退出申请` | 函数：`quitApplyDelete` | API文件：`src/api/zijijin/index.js:645` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tcjl/index.vue`
- `POST quitApply/add` | 接口名：`新增项目退出申请` | 函数：`quitApplySave` | API文件：`src/api/zijijin/index.js:636` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tcjl/Modify.vue`
- `GET /quitApply/detail/${id}` | 接口名：`获取项目退出申请详情` | 函数：`quitApplyDetail` | API文件：`src/api/zijijin/index.js:653` | 来源组件：`src/views/fundPlat/tzzjjDetail/components/tcjl/Modify.vue`、`src/views/fundPlat/tzzjjDetail/components/tcjl/View.vue`

### 文件库
- 组件文件：`src/views/fundPlat/zijijin/tzzjj/list/component/baseChangeRecord.vue`
- `POST /handleRecord/list` | 接口名：`变更记录列表` | 函数：`recordList` | API文件：`src/api/mujijin/index.js:309` | 来源组件：`src/views/fundPlat/zijijin/tzzjj/list/component/baseChangeRecord.vue`

# 前端URL后端匹配（前端URL后端匹配接口清单）

## 说明
- 扫描 src/api 下所有前端接口定义，按 method + URL 归一化后匹配后端 controller。
- URL 归一化会去掉 `${api.urlApi}`、query 参数和模板变量；method 不确定时，如果后端路径唯一也视为匹配成功。
- 只有能在后端 @RequestMapping/GetMapping/PostMapping 等路径中找到，并且能回填 @ApiOperation(value) 的接口会输出。
- 后端 @Api(tags) 只用于匹配和补充定位；能定位到页面时，追加到对应一级模块和页面二级模块中。

## 入口文件
- `src/api`

## 模块接口

### 数据大屏
- 组件文件：`src/api/daping.js`
- `POST /dataScreen/businessIndicators` | 接口名：`关键经营指标接口` | 函数：`getBusinessIndicators` | API文件：`src/api/daping.js:4` | 来源组件：`src/api/daping.js`
- `POST /dataScreen/fundBenefit` | 接口名：`基金效益指标` | 函数：`getFundBenefit` | API文件：`src/api/daping.js:13` | 来源组件：`src/api/daping.js`
- `POST /dataScreen/fundBuildInfo` | 接口名：`基金设立情况` | 函数：`getFundBuildInfo` | API文件：`src/api/daping.js:22` | 来源组件：`src/api/daping.js`
- `POST /dataScreen/fundConstitute` | 接口名：`基金资金构成` | 函数：`getFundConstitute` | API文件：`src/api/daping.js:31` | 来源组件：`src/api/daping.js`
- `POST /dataScreen/fundOperateList` | 接口名：`基金运营情况-柱状图` | 函数：`getFundOperateList` | API文件：`src/api/daping.js:40` | 来源组件：`src/api/daping.js`
- `POST /dataScreen/projRegionList` | 接口名：`项目地域分布` | 函数：`getProjRegionList` | API文件：`src/api/daping.js:49` | 来源组件：`src/api/daping.js`
- `POST /dataScreen/projEarningsList` | 接口名：`项目收益情况` | 函数：`getProjEarningsList` | API文件：`src/api/daping.js:58` | 来源组件：`src/api/daping.js`
- `POST /dataScreen/projBusinessList` | 接口名：`项目行业分布` | 函数：`getProjBusinessList` | API文件：`src/api/daping.js:67` | 来源组件：`src/api/daping.js`
- `POST /dataScreen/projPhaseList` | 接口名：`项目阶段分布` | 函数：`getProjPhaseList` | API文件：`src/api/daping.js:76` | 来源组件：`src/api/daping.js`

### 管理人信息
- 组件文件：`src/api/ei-web/McInfo.js`, `src/api/ei-web/fundDetail.js`, `src/api/ei-web/projPart.js`, `src/api/jincai/apiServer.js`, `src/api/jincai/fundPlat/apiServer.js`
- `POST /fundMcInfo/add` | 接口名：`基金管理人新增` | 函数：`fundMcInfoAdd` | API文件：`src/api/ei-web/McInfo.js:4` | 来源组件：`src/api/ei-web/McInfo.js`、`src/api/jincai/apiServer.js`、`src/api/jincai/fundPlat/apiServer.js`
- `POST /fundMc/check` | 接口名：`检查管理人人是否存在` | 函数：`fundMcCheck` | API文件：`src/api/ei-web/McInfo.js:11` | 来源组件：`src/api/ei-web/McInfo.js`
- `POST /fundMcInfoList` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/ei-web/McInfo.js:20` | 来源组件：`src/api/ei-web/McInfo.js`
- `POST /fundMcInfo/update` | 接口名：`基金管理人编辑` | 函数：`fundMcInfoUpdate` | API文件：`src/api/ei-web/McInfo.js:43` | 来源组件：`src/api/ei-web/McInfo.js`
- `GET /fundMcInfo/detail` | 接口名：`基金管理人详情` | 函数：`fundMcInfoDetail` | API文件：`src/api/ei-web/McInfo.js:52` | 来源组件：`src/api/ei-web/McInfo.js`
- `POST /manageTeam/list` | 接口名：`列表` | 函数：`manageList` | API文件：`src/api/ei-web/fundDetail.js:368` | 来源组件：`src/api/ei-web/fundDetail.js`
- `POST /manageTeam/add` | 接口名：`新增` | 函数：`manageAdd` | API文件：`src/api/ei-web/fundDetail.js:376` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /manageTeam/detail/${id}` | 接口名：`获取详情` | 函数：`manageDetail` | API文件：`src/api/ei-web/fundDetail.js:384` | 来源组件：`src/api/ei-web/fundDetail.js`
- `DELETE /manageTeam/delete/${id}` | 接口名：`删除` | 函数：`manageDelete` | API文件：`src/api/ei-web/fundDetail.js:391` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /fundMc/projObjectList` | 接口名：`企业获取项目列表` | 函数：`projObjectList` | API文件：`src/api/ei-web/projPart.js:1069` | 来源组件：`src/api/ei-web/projPart.js`
- `GET ${api.urlApi}fundMcInfoList?pageSize=${
        params.pageSize ? params.pageSize : '10'
      }&currPage=${params.currPage ? params.currPage : '1'}&mcName=${
        params.mcName ? params.mcName : ''
      }&type=${params.type ? params.type : ''}` | 接口名：`基金管理人列表` | 函数：`fundMcInfoList` | API文件：`src/api/jincai/apiServer.js:213` | 来源组件：`src/api/jincai/apiServer.js`、`src/api/jincai/fundPlat/apiServer.js`

### 投资信息接口
- 组件文件：`src/api/ei-web/McInfo.js`, `src/api/ei-web/afterVote.js`, `src/api/ei-web/common.js`, `src/api/ei-web/externalProj.js`, `src/api/ei-web/projPart.js`, `src/api/ei-web/reinvestment.js`, `src/api/ei-web/resourcePool.js`, `src/api/home.js`, `src/api/mujijin/index.js`, `src/api/project/index.js`, `src/api/report.js`, `src/api/zijijin/index.js`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`projfunderList` | API文件：`src/api/ei-web/McInfo.js:27` | 来源组件：`src/api/ei-web/McInfo.js`、`src/api/ei-web/resourcePool.js`、`src/api/mujijin/index.js`、`src/api/report.js`
- `GET /proj/initAfter` | 接口名：`投后信息初始化` | 函数：`initAfter` | API文件：`src/api/ei-web/afterVote.js:80` | 来源组件：`src/api/ei-web/afterVote.js`、`src/api/ei-web/projPart.js`、`src/api/project/index.js`
- `GET /proj/getUserButtonPermissions` | 接口名：`登录后获取用户按钮功能权限` | 函数：`getUserButtonPermissions` | API文件：`src/api/ei-web/common.js:154` | 来源组件：`src/api/ei-web/common.js`、`src/api/ei-web/projPart.js`
- `POST /proj/directList` | 接口名：`外部直投项目列表` | 函数：`directList` | API文件：`src/api/ei-web/externalProj.js:3` | 来源组件：`src/api/ei-web/externalProj.js`
- `POST /proj/notInHZList` | 接口名：`不属于杭州市内的项目` | 函数：`notInHZList` | API文件：`src/api/ei-web/externalProj.js:10` | 来源组件：`src/api/ei-web/externalProj.js`
- `POST /proj/addStock` | 接口名：`外部新增股权项目` | 函数：`addStock` | API文件：`src/api/ei-web/externalProj.js:17` | 来源组件：`src/api/ei-web/externalProj.js`
- `DELETE /proj/delete/${id}` | 接口名：`删除项目信息` | 函数：`delProj` | API文件：`src/api/ei-web/externalProj.js:24` | 来源组件：`src/api/ei-web/externalProj.js`、`src/api/project/index.js`、`src/api/zijijin/index.js`
- `GET /proj/stockDetail` | 接口名：`外部股权项目详情` | 函数：`stockDetail` | API文件：`src/api/ei-web/externalProj.js:30` | 来源组件：`src/api/ei-web/externalProj.js`
- `POST /proj/addSubFund` | 接口名：`外部新增子基金项目` | 函数：`addSubFund` | API文件：`src/api/ei-web/externalProj.js:37` | 来源组件：`src/api/ei-web/externalProj.js`
- `POST /proj/outerList` | 接口名：`外部项目列表` | 函数：`outerList` | API文件：`src/api/ei-web/externalProj.js:201` | 来源组件：`src/api/ei-web/externalProj.js`
- `POST /proj/investAfterProjList` | 接口名：`基金投后项目清单列表` | 函数：`projinvestAfterProjList` | API文件：`src/api/ei-web/projPart.js:85` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /proj/investProjDetail/${id}` | 接口名：`参股基金已投项目清单详情` | 函数：`projinvestProjDetail` | API文件：`src/api/ei-web/projPart.js:163` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /proj/list` | 接口名：`项目列表` | 函数：`projlist` | API文件：`src/api/ei-web/projPart.js:1076` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /proj/saveInvestProj` | 接口名：`保存参股基金已投项目清单` | 函数：`projsaveInvestProj` | API文件：`src/api/ei-web/projPart.js:1288` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /proj/getUID` | 接口名：`项目id获取接口` | 函数：`getUID` | API文件：`src/api/ei-web/reinvestment.js:95` | 来源组件：`src/api/ei-web/reinvestment.js`
- `POST /proj/deleteIds` | 接口名：`删除项目信息` | 函数：`delSubProj` | API文件：`src/api/ei-web/reinvestment.js:108` | 来源组件：`src/api/ei-web/reinvestment.js`
- `POST /proj/addProj` | 接口名：`项目新增/更新/申请入库` | 函数：`addProject` | API文件：`src/api/ei-web/resourcePool.js:3` | 来源组件：`src/api/ei-web/resourcePool.js`、`src/api/project/index.js`
- `POST /proj/resourcePool` | 接口名：`资源池列表` | 函数：`ProjectListData` | API文件：`src/api/ei-web/resourcePool.js:11` | 来源组件：`src/api/ei-web/resourcePool.js`
- `DELETE /proj/deletePool/${id}` | 接口名：`删除资源池` | 函数：`deleteProject` | API文件：`src/api/ei-web/resourcePool.js:19` | 来源组件：`src/api/ei-web/resourcePool.js`
- `GET /proj/companyInfo/${enterpriseId}` | 接口名：`获取入库申请企业信息` | 函数：`getStockInfo` | API文件：`src/api/ei-web/resourcePool.js:26` | 来源组件：`src/api/ei-web/resourcePool.js`
- `POST /proj/resourcePoolExport` | 接口名：`资源池列表导出` | 函数：`exportInfo` | API文件：`src/api/ei-web/resourcePool.js:66` | 来源组件：`src/api/ei-web/resourcePool.js`
- `POST /proj/applyList` | 接口名：`资源池申请列表` | 函数：`getResourceList` | API文件：`src/api/ei-web/resourcePool.js:122` | 来源组件：`src/api/ei-web/resourcePool.js`
- `GET /proj/projCode` | 接口名：`项目编码获取` | 函数：`getProjCode` | API文件：`src/api/ei-web/resourcePool.js:141` | 来源组件：`src/api/ei-web/resourcePool.js`
- `POST /proj/inProcessList` | 接口名：`推进中项目列表` | 函数：`GetInProcessList` | API文件：`src/api/home.js:4` | 来源组件：`src/api/home.js`、`src/api/report.js`
- `POST /proj/inProcessListExport` | 接口名：`推进中项目导出` | 函数：`InProcessListExport` | API文件：`src/api/home.js:13` | 来源组件：`src/api/home.js`
- `POST /proj/projInFundList` | 接口名：`基金里子基金列表/股权项目列表` | 函数：`projInFundList` | API文件：`src/api/mujijin/index.js:376` | 来源组件：`src/api/mujijin/index.js`
- `GET /proj/fundOverview` | 接口名：`子基金/股权项目数据概览` | 函数：`fundOverview` | API文件：`src/api/mujijin/index.js:383` | 来源组件：`src/api/mujijin/index.js`
- `GET /proj/attractOverview` | 接口名：`招商引资数据概览` | 函数：`attractOverview` | API文件：`src/api/mujijin/index.js:390` | 来源组件：`src/api/mujijin/index.js`
- `POST /proj/attractProjInFundList` | 接口名：`基金里招商引资项目列表` | 函数：`attractProjInFundList` | API文件：`src/api/mujijin/index.js:397` | 来源组件：`src/api/mujijin/index.js`
- `POST /proj/list` | 接口名：`项目列表` | 函数：`projList` | API文件：`src/api/project/index.js:4` | 来源组件：`src/api/project/index.js`
- `GET /proj/listForInvestor?projObject=${projObject}&projId=${projId}` | 接口名：`项目企业维度顶部项目信息列表` | 函数：`projlistForInvestor` | API文件：`src/api/project/index.js:18` | 来源组件：`src/api/project/index.js`
- `POST /proj/enterpriseList` | 接口名：`企业维度列表` | 函数：`projenterpriseList` | API文件：`src/api/project/index.js:31` | 来源组件：`src/api/project/index.js`
- `POST /proj/afterList` | 接口名：`企业维度列表` | 函数：`projafterList` | API文件：`src/api/project/index.js:38` | 来源组件：`src/api/project/index.js`
- `GET /proj/detail/${id}` | 接口名：`获取项目详情` | 函数：`projInfoDetail` | API文件：`src/api/project/index.js:62` | 来源组件：`src/api/project/index.js`
- `GET /proj/companyHeadInfo?enterpriseId=${enterpriseId}&inveId=${inveId}&projId=${projId}` | 接口名：`获取企业维度头部信息` | 函数：`companyHeadInfo` | API文件：`src/api/project/index.js:95` | 来源组件：`src/api/project/index.js`
- `PUT /proj/updateProjStatus` | 接口名：`更新项目状态` | 函数：`updateProjStatus` | API文件：`src/api/project/index.js:239` | 来源组件：`src/api/project/index.js`
- `GET /proj/managerList` | 接口名：`项目经理查询` | 函数：`getManagerList` | API文件：`src/api/report.js:423` | 来源组件：`src/api/report.js`
- `POST /proj/investProjList` | 接口名：`基金已投项目清单列表` | 函数：`projinvestProjList` | API文件：`src/api/zijijin/index.js:263` | 来源组件：`src/api/zijijin/index.js`
- `POST /proj/investHoldProjList` | 接口名：`控股基金已投项目清单` | 函数：`projinvestHoldProjList` | API文件：`src/api/zijijin/index.js:270` | 来源组件：`src/api/zijijin/index.js`
- `GET /proj/investProjDelete/${id}` | 接口名：`参股基金已投项目清单删除` | 函数：`projinvestProjDelete` | API文件：`src/api/zijijin/index.js:438` | 来源组件：`src/api/zijijin/index.js`

### 银行信息
- 组件文件：`src/api/ei-web/accountInfo.js`
- `POST /bank/list` | 接口名：`银行信息表列表` | 函数：`bankList` | API文件：`src/api/ei-web/accountInfo.js:3` | 来源组件：`src/api/ei-web/accountInfo.js`
- `DELETE /bank/delete/${id}` | 接口名：`删除银行信息表` | 函数：`bankDel` | API文件：`src/api/ei-web/accountInfo.js:17` | 来源组件：`src/api/ei-web/accountInfo.js`
- `GET /bank/detail/${id}` | 接口名：`获取银行信息表详情` | 函数：`bankDetail` | API文件：`src/api/ei-web/accountInfo.js:24` | 来源组件：`src/api/ei-web/accountInfo.js`
- `POST /bank/add` | 接口名：`新增银行信息表` | 函数：`bankAdd` | API文件：`src/api/ei-web/accountInfo.js:31` | 来源组件：`src/api/ei-web/accountInfo.js`

### 投后管理报告
- 组件文件：`src/api/ei-web/afterReport.js`
- `POST /afterReport/list` | 接口名：`投后管理报告列表` | 函数：`afterReportList` | API文件：`src/api/ei-web/afterReport.js:22` | 来源组件：`src/api/ei-web/afterReport.js`
- `GET /afterReport/generateFund/${id}` | 接口名：`根据基金id获取基金投后报告` | 函数：`afterReportGenerateFund` | API文件：`src/api/ei-web/afterReport.js:31` | 来源组件：`src/api/ei-web/afterReport.js`
- `GET /afterReport/detail/${id}` | 接口名：`获取投后管理报告详情` | 函数：`afterReportDetail` | API文件：`src/api/ei-web/afterReport.js:39` | 来源组件：`src/api/ei-web/afterReport.js`
- `POST /afterReport/add` | 接口名：`新增投后管理报告` | 函数：`afterReportAdd` | API文件：`src/api/ei-web/afterReport.js:48` | 来源组件：`src/api/ei-web/afterReport.js`
- `GET /afterReport/sendNotice?id=${id}` | 接口名：`投后报告上次终版报告后发送知会` | 函数：`sendNotice` | API文件：`src/api/ei-web/afterReport.js:55` | 来源组件：`src/api/ei-web/afterReport.js`
- `GET /afterReport/exportCompanyReport` | 接口名：`导出企业投后管理报告` | 函数：`afterReportExportCompanyReport` | API文件：`src/api/ei-web/afterReport.js:62` | 来源组件：`src/api/ei-web/afterReport.js`
- `DELETE /afterReport/delete/${id}` | 接口名：`删除投后管理报告` | 函数：`afterReportDelete` | API文件：`src/api/ei-web/afterReport.js:72` | 来源组件：`src/api/ei-web/afterReport.js`
- `GET /afterReport/generateCompany` | 接口名：`根据企业id  生成企业投后报告数据` | 函数：`afterReportGenerateCompany` | API文件：`src/api/ei-web/afterReport.js:81` | 来源组件：`src/api/ei-web/afterReport.js`

### 投后事项
- 组件文件：`src/api/ei-web/afterVote.js`, `src/api/ei-web/common.js`, `src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `POST /afterVote/list` | 接口名：`列表` | 函数：`list` | API文件：`src/api/ei-web/afterVote.js:3` | 来源组件：`src/api/ei-web/afterVote.js`
- `POST /afterVote/afterList` | 接口名：`列表` | 函数：`afterList` | API文件：`src/api/ei-web/afterVote.js:10` | 来源组件：`src/api/ei-web/afterVote.js`
- `POST /afterVote/add` | 接口名：`新增` | 函数：`add` | API文件：`src/api/ei-web/afterVote.js:18` | 来源组件：`src/api/ei-web/afterVote.js`
- `POST /afterVote/addAfterVote` | 接口名：`基金-投后表决事项新增、编辑` | 函数：`addAfterVote` | API文件：`src/api/ei-web/afterVote.js:25` | 来源组件：`src/api/ei-web/afterVote.js`
- `POST /afterVote/updateVote` | 接口名：`投后表决流程中修改数据` | 函数：`updateVote` | API文件：`src/api/ei-web/afterVote.js:33` | 来源组件：`src/api/ei-web/afterVote.js`
- `POST /afterVote/addProjAfterVote` | 接口名：`基金-投后表决事项新增、编辑` | 函数：`addProjAfterVote` | API文件：`src/api/ei-web/afterVote.js:41` | 来源组件：`src/api/ei-web/afterVote.js`
- `GET /afterVote/detail/${id}` | 接口名：`获取详情` | 函数：`detail` | API文件：`src/api/ei-web/afterVote.js:48` | 来源组件：`src/api/ei-web/afterVote.js`
- `GET /afterVote/fundDetail/${id}` | 接口名：`基金-投后投委会详情` | 函数：`afterDetail` | API文件：`src/api/ei-web/afterVote.js:54` | 来源组件：`src/api/ei-web/afterVote.js`
- `GET /afterVote/afterVoteDetail/${id}` | 接口名：`投后表决事项` | 函数：`afterVoteDetail` | API文件：`src/api/ei-web/afterVote.js:61` | 来源组件：`src/api/ei-web/afterVote.js`
- `DELETE /afterVote/delete/${id}` | 接口名：`删除` | 函数：`del` | API文件：`src/api/ei-web/afterVote.js:67` | 来源组件：`src/api/ei-web/afterVote.js`、`src/api/zijijin/index.js`
- `DELETE /afterVote/fundDelete/${id}` | 接口名：`删除` | 函数：`fundDelete` | API文件：`src/api/ei-web/afterVote.js:73` | 来源组件：`src/api/ei-web/afterVote.js`
- `GET /fund/initAfter` | 接口名：`基金投后表决事项` | 函数：`fundInitAfter` | API文件：`src/api/ei-web/afterVote.js:111` | 来源组件：`src/api/ei-web/afterVote.js`
- `GET /proj/init` | 接口名：`基金投后表决事项` | 函数：`projInitAfter` | API文件：`src/api/ei-web/afterVote.js:119` | 来源组件：`src/api/ei-web/afterVote.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `GET /afterVote/detailMc/${id}` | 接口名：`获取详情` | 函数：`afterVotedetailMc` | API文件：`src/api/ei-web/projPart.js:231` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /afterVote/addMc` | 接口名：`新增` | 函数：`afterVoteaddMc` | API文件：`src/api/ei-web/projPart.js:1426` | 来源组件：`src/api/ei-web/projPart.js`
- `POST afterVote/listMc` | 接口名：`下属公司流程列表` | 函数：`afterVotelistMc` | API文件：`src/api/zijijin/index.js:347` | 来源组件：`src/api/zijijin/index.js`

### 项目合同文件
- 组件文件：`src/api/ei-web/afterVote.js`, `src/api/ei-web/common.js`, `src/api/ei-web/projPart.js`, `src/api/jincai/fundPlat/apiServer.js`, `src/api/project/index.js`, `src/api/zijijin/index.js`
- `GET /dispatch/detailByEnts` | 接口名：`获取投资协议数据表_我方投资金额累加_自有投资金额累加` | 函数：`detailByEnts` | API文件：`src/api/ei-web/afterVote.js:88` | 来源组件：`src/api/ei-web/afterVote.js`
- `POST /contractFile/updateFlow` | 接口名：`流程中更新` | 函数：`contractFileUpdateFlow` | API文件：`src/api/ei-web/common.js:118` | 来源组件：`src/api/ei-web/common.js`
- `GET /contractFile/listAggree` | 接口名：`投资协议数据表列表` | 函数：`contractFilelistAggree` | API文件：`src/api/ei-web/projPart.js:823` | 来源组件：`src/api/ei-web/projPart.js`
- `DELETE /contractFile/deleteAggree/${id}` | 接口名：`删除投资协议数据表` | 函数：`contractFiledeleteAggree` | API文件：`src/api/ei-web/projPart.js:845` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /contractFile/detail/${id}` | 接口名：`获取项目合同文件信息详情` | 函数：`contractFiledetail` | API文件：`src/api/ei-web/projPart.js:858` | 来源组件：`src/api/ei-web/projPart.js`、`src/api/project/index.js`、`src/api/zijijin/index.js`
- `GET /contractFile/afterDetail/${id}` | 接口名：`获取项目合同文件信息详情` | 函数：`contractFileAfterDetail` | API文件：`src/api/ei-web/projPart.js:865` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /contractFile/getCode` | 接口名：`获取协议编码` | 函数：`contractFilegetCode` | API文件：`src/api/ei-web/projPart.js:888` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /contractFile/addAggree` | 接口名：`新增投资协议` | 函数：`addAggree` | API文件：`src/api/ei-web/projPart.js:896` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /contractFile/addFundAggree` | 接口名：`基金新增投资协议` | 函数：`addFundAggree` | API文件：`src/api/ei-web/projPart.js:903` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /dispatch/listCompany` | 接口名：`获取基金和管理人公司数据` | 函数：`dispatchListCompany` | API文件：`src/api/ei-web/projPart.js:920` | 来源组件：`src/api/ei-web/projPart.js`
- `GET ${api.urlApi}projContractFile/detainfo/${params.fileId}` | 接口名：`详情` | 函数：`projContractFileDetail` | API文件：`src/api/jincai/fundPlat/apiServer.js:724` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST /contractFile/listByProjObject` | 接口名：`退出执行协议查询接口` | 函数：`contractFilelistByProjObject` | API文件：`src/api/project/index.js:24` | 来源组件：`src/api/project/index.js`
- `POST /contractFile/list` | 接口名：`项目合同文件信息列表` | 函数：`contractFileList` | API文件：`src/api/project/index.js:169` | 来源组件：`src/api/project/index.js`、`src/api/zijijin/index.js`
- `DELETE /contractFile/delete/${id}` | 接口名：`删除项目合同文件信息` | 函数：`contractFileDel` | API文件：`src/api/project/index.js:198` | 来源组件：`src/api/project/index.js`、`src/api/zijijin/index.js`
- `POST contractFile/contractQuery` | 接口名：`基金合同投资子基金综合查询` | 函数：`contractQuery` | API文件：`src/api/zijijin/index.js:661` | 来源组件：`src/api/zijijin/index.js`
- `POST contractFile/contractQueryExport` | 接口名：`基金合同投资子基金综合查询导出` | 函数：`contractQueryExport` | API文件：`src/api/zijijin/index.js:669` | 来源组件：`src/api/zijijin/index.js`

### 用印申请
- 组件文件：`src/api/ei-web/afterVote.js`
- `GET /fundSeal/page` | 接口名：`用印申请表列表` | 函数：`fundSealPage` | API文件：`src/api/ei-web/afterVote.js:104` | 来源组件：`src/api/ei-web/afterVote.js`

### 项目进展
- 组件文件：`src/api/ei-web/businessView.js`
- `POST /projectProgress/list` | 接口名：`项目进展列表` | 函数：`projectProgressList` | API文件：`src/api/ei-web/businessView.js:44` | 来源组件：`src/api/ei-web/businessView.js`

### 企业详情页面产权树（股权结构图）
- 组件文件：`src/api/ei-web/businessView.js`
- `GET /projectPC/GetCompanyEquityShareMap?projObject=${projObject}` | 接口名：`通过企业ID获取股权穿透图` | 函数：`getCompanyEquityShareMap` | API文件：`src/api/ei-web/businessView.js:53` | 来源组件：`src/api/ei-web/businessView.js`

### 直投项目-企业维度
- 组件文件：`src/api/ei-web/businessView.js`
- `GET /entInfoDetail?projectObject=${projectObject}&inveId=${inveId}&groupIdS=${groupId}&memberId=${memberId}&projType=${projType}` | 接口名：`获取企业+项目基本信息` | 函数：`entInfoDetail` | API文件：`src/api/ei-web/businessView.js:78` | 来源组件：`src/api/ei-web/businessView.js`

### 后续融资
- 组件文件：`src/api/ei-web/businessView.js`, `src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `GET /followupFinancing/followupFinancingList?projObject=${data.projObject}&inveId=${data.inveId}&pageSize=${data.pageSize}&currPage=${data.currPage}&projType=${data.projType}` | 接口名：`获取后续融资列表` | 函数：`followupFinancingList` | API文件：`src/api/ei-web/businessView.js:141` | 来源组件：`src/api/ei-web/businessView.js`
- `GET /followupFinancing/detail/${financingId}` | 接口名：`详细信息` | 函数：`followupFinancingDetail` | API文件：`src/api/ei-web/businessView.js:164` | 来源组件：`src/api/ei-web/businessView.js`、`src/api/ei-web/projPart.js`
- `GET /followupFinancing/delete?financingId=${financingId}` | 接口名：`删除信息` | 函数：`followupFinancingDelete` | API文件：`src/api/ei-web/businessView.js:171` | 来源组件：`src/api/ei-web/businessView.js`、`src/api/zijijin/index.js`
- `POST /followupFinancing/save` | 接口名：`保存后续融资` | 函数：`followupFinancingsave` | API文件：`src/api/ei-web/projPart.js:1352` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /followupFinancing/followupFinancingList` | 接口名：`获取后续融资列表` | 函数：`followupFinancingfollowupFinancingList` | API文件：`src/api/zijijin/index.js:284` | 来源组件：`src/api/zijijin/index.js`

### 战略性新兴产业
- 组件文件：`src/api/ei-web/businessView.js`, `src/api/jincai/apiServer.js`, `src/api/jincai/fundPlat/apiServer.js`, `src/api/zijijin/index.js`
- `GET commTNew/getCommTNewList?id=${id}` | 接口名：`查询战略性新兴产业` | 函数：`getCommTNewList` | API文件：`src/api/ei-web/businessView.js:611` | 来源组件：`src/api/ei-web/businessView.js`、`src/api/jincai/apiServer.js`、`src/api/jincai/fundPlat/apiServer.js`、`src/api/zijijin/index.js`

### 股权投
- 组件文件：`src/api/ei-web/businessView.js`
- `POST /enteMFina/addEnteMFinaInfo` | 接口名：`财务新增` | 函数：`addEnteMFinaInfoNew` | API文件：`src/api/ei-web/businessView.js:660` | 来源组件：`src/api/ei-web/businessView.js`
- `POST /enteMFina/updateEnteMFinaInfo` | 接口名：`财务更新` | 函数：`updateEnteMFinaInfoNew` | API文件：`src/api/ei-web/businessView.js:668` | 来源组件：`src/api/ei-web/businessView.js`
- `GET /enteMFina/fundEnteMFinaInfo/detail/${pkId}` | 接口名：`财务详情` | 函数：`fundEnteMFinaInfoDetailNew` | API文件：`src/api/ei-web/businessView.js:676` | 来源组件：`src/api/ei-web/businessView.js`
- `GET /enteMFina/deleteEnteMFinaInfo?pkId=${pkId}` | 接口名：`财务删除` | 函数：`deleteEnteMFinaInfoNew` | API文件：`src/api/ei-web/businessView.js:683` | 来源组件：`src/api/ei-web/businessView.js`
- `POST /enteMFina/enteMFinaInfoForChart` | 接口名：`财务-统计图` | 函数：`enteMFinaInfoForChartNew` | API文件：`src/api/ei-web/businessView.js:690` | 来源组件：`src/api/ei-web/businessView.js`
- `POST /enteMFina/enteMFinaInfoList` | 接口名：`财务列表` | 函数：`enteMFinaInfoListNew` | API文件：`src/api/ei-web/businessView.js:698` | 来源组件：`src/api/ei-web/businessView.js`

### 会议记录
- 组件文件：`src/api/ei-web/businessView.js`
- `POST /meetingRecord/list` | 接口名：`列表` | 函数：`meetingRecordList` | API文件：`src/api/ei-web/businessView.js:706` | 来源组件：`src/api/ei-web/businessView.js`
- `POST /meetingRecord/save` | 接口名：`保存` | 函数：`meetingRecordSave` | API文件：`src/api/ei-web/businessView.js:714` | 来源组件：`src/api/ei-web/businessView.js`
- `GET /meetingRecord/detail/${id}` | 接口名：`获取详情` | 函数：`meetingRecordDetail` | API文件：`src/api/ei-web/businessView.js:722` | 来源组件：`src/api/ei-web/businessView.js`
- `DELETE /meetingRecord/delete/${id}` | 接口名：`删除` | 函数：`meetingRecordDelete` | API文件：`src/api/ei-web/businessView.js:729` | 来源组件：`src/api/ei-web/businessView.js`

### 新增基金
- 组件文件：`src/api/ei-web/common.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 基本信息
- 组件文件：`src/api/ei-web/common.js`, `src/api/ei-web/fundDetail.js`, `src/api/jincai/apiServer.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `GET /entBaseInfo/entInfoByEntId/${enteId}` | 接口名：`获取企业基本信息` | 函数：`entInfoByEntId` | API文件：`src/api/ei-web/fundDetail.js:300` | 来源组件：`src/api/ei-web/fundDetail.js`、`src/api/jincai/apiServer.js`

### 基金立项
- 组件文件：`src/api/ei-web/common.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 协议签订
- 组件文件：`src/api/ei-web/common.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 基金出资
- 组件文件：`src/api/ei-web/common.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### PreProject
- 组件文件：`src/api/ei-web/common.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 投前项目列表
- 组件文件：`src/api/ei-web/common.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 投后项目列表
- 组件文件：`src/api/ei-web/common.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 项目立项
- 组件文件：`src/api/ei-web/common.js`, `src/api/ei-web/projAppInfo.js`, `src/api/jincai/fundPlat/apiServer.js`, `src/api/project/index.js`, `src/api/zijijin/index.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `POST /projAppInfo/updateFlow` | 接口名：`立项流程中更新` | 函数：`projAppInfoUpdateFlow` | API文件：`src/api/ei-web/common.js:110` | 来源组件：`src/api/ei-web/common.js`、`src/api/ei-web/projAppInfo.js`、`src/api/jincai/fundPlat/apiServer.js`
- `GET /projAppInfo/detail/${id}` | 接口名：`获取项目立项信息详情` | 函数：`detail` | API文件：`src/api/ei-web/projAppInfo.js:3` | 来源组件：`src/api/ei-web/projAppInfo.js`、`src/api/project/index.js`、`src/api/zijijin/index.js`
- `POST /projAppInfo/add` | 接口名：`新增项目立项信息` | 函数：`add` | API文件：`src/api/ei-web/projAppInfo.js:10` | 来源组件：`src/api/ei-web/projAppInfo.js`、`src/api/project/index.js`、`src/api/zijijin/index.js`
- `POST ${api.urlApi}projAppInfo/appInfo/saveAppInfo` | 接口名：`投资决策` | 函数：`saveDecision` | API文件：`src/api/jincai/fundPlat/apiServer.js:273` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST ${api.urlApi}projAppInfo/appInfo/appInfoDetail` | 接口名：`投资决策详情` | 函数：`detailDecision` | API文件：`src/api/jincai/fundPlat/apiServer.js:281` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`

### 所属企业预审会
- 组件文件：`src/api/ei-web/common.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 所属企业投决会
- 组件文件：`src/api/ei-web/common.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 资本投审会
- 组件文件：`src/api/ei-web/common.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 项目出资
- 组件文件：`src/api/ei-web/common.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 企业基本信息
- 组件文件：`src/api/ei-web/common.js`, `src/api/ei-web/fundDetail.js`, `src/api/jincai/apiServer.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `GET /entBaseInfo/entInfoByEntId/${enteId}` | 接口名：`获取企业基本信息` | 函数：`entInfoByEntId` | API文件：`src/api/ei-web/fundDetail.js:300` | 来源组件：`src/api/ei-web/fundDetail.js`、`src/api/jincai/apiServer.js`

### 后续融资管理
- 组件文件：`src/api/ei-web/common.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 盈利预测
- 组件文件：`src/api/ei-web/common.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 投资决策
- 组件文件：`src/api/ei-web/common.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 协议列表
- 组件文件：`src/api/ei-web/common.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 投资资金支付
- 组件文件：`src/api/ei-web/common.js`, `src/api/ei-web/projPart.js`, `src/api/jincai/apiServer.js`, `src/api/jincai/fundPlat/apiServer.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
- `POST /paymentRequest/saveInveMoney` | 接口名：`项目投管-新增出资` | 函数：`saveInveMoney` | API文件：`src/api/ei-web/projPart.js:353` | 来源组件：`src/api/ei-web/projPart.js`、`src/api/jincai/fundPlat/apiServer.js`
- `GET /paymentRequest/delete?ids=${query}` | 接口名：`基金出资删除` | 函数：`deleteInveMoney` | API文件：`src/api/ei-web/projPart.js:362` | 来源组件：`src/api/ei-web/projPart.js`、`src/api/jincai/fundPlat/apiServer.js`
- `GET /paymentRequest/detaiInfo/${query}` | 接口名：`查询投资款拨付记录详情` | 函数：`detaiInfoInveMoney` | API文件：`src/api/ei-web/projPart.js:370` | 来源组件：`src/api/ei-web/projPart.js`、`src/api/jincai/fundPlat/apiServer.js`
- `POST ${api.urlApi}paymentRequest/add` | 接口名：`新增投资款拨付` | 函数：`paymentRequestAdd` | API文件：`src/api/jincai/apiServer.js:808` | 来源组件：`src/api/jincai/apiServer.js`、`src/api/jincai/fundPlat/apiServer.js`
- `GET ${api.urlApi}paymentRequest/addInfo?projId=${params.projId}&inveId=${params.inveId}` | 接口名：`新增投资款拨付带出初始值` | 函数：`paymentRequestAddInfo` | API文件：`src/api/jincai/apiServer.js:824` | 来源组件：`src/api/jincai/apiServer.js`、`src/api/jincai/fundPlat/apiServer.js`
- `POST ${api.urlApi}paymentRequest/update/${params.pqId}` | 接口名：`修改` | 函数：`paymentRequestUpdate` | API文件：`src/api/jincai/apiServer.js:832` | 来源组件：`src/api/jincai/apiServer.js`
- `GET ${api.urlApi}fundShare/startWork?pqId=${params.pqId}&fundId=${params.fundId
      }&projId=${params.projId}&investorId=${params.investorId}&currId=${params.currId
      }&isProj=${params.isProj}` | 接口名：`财务发起流程` | 函数：`fundShareInfoStartWork` | API文件：`src/api/jincai/fundPlat/apiServer.js:816` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `GET ${api.urlApi}paymentRequest/getProjInfo?projId=${params.projId}` | 接口名：`投管流程出资-带出初始值` | 函数：`paymentRequestGetProjInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:1478` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `GET ${api.urlApi}xjl/check/${params.projId}` | 接口名：`投管流程出资-查看列表是否有审核中的数据` | 函数：`xjlCheck` | API文件：`src/api/jincai/fundPlat/apiServer.js:1804` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`

### 退出记录
- 组件文件：`src/api/ei-web/common.js`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`

### 投票
- 组件文件：`src/api/ei-web/common.js`, `src/api/ei-web/investMeeting.js`, `src/api/jincai/fundPlat/apiServer.js`
- `GET /commTvoteMag/detailsList?id=${params.id}&subjType=${params.subjType}&processInstId=${params.processInstId}` | 接口名：`投票详情(多轮投票详情)` | 函数：`commTvoteMagDetails` | API文件：`src/api/ei-web/common.js:86` | 来源组件：`src/api/ei-web/common.js`、`src/api/jincai/fundPlat/apiServer.js`
- `POST /commTvoteMag/add` | 接口名：`投委会投票人员新增` | 函数：`commTvoteMagAdd` | API文件：`src/api/ei-web/common.js:94` | 来源组件：`src/api/ei-web/common.js`、`src/api/jincai/fundPlat/apiServer.js`
- `GET /commTvoteMag/details` | 接口名：`投票详情` | 函数：`investList` | API文件：`src/api/ei-web/investMeeting.js:85` | 来源组件：`src/api/ei-web/investMeeting.js`
- `POST /commTvoteMag/update` | 接口名：`人员投票汇总投票结果` | 函数：`investSumUpd` | API文件：`src/api/ei-web/investMeeting.js:97` | 来源组件：`src/api/ei-web/investMeeting.js`、`src/api/jincai/fundPlat/apiServer.js`

### 人员投票
- 组件文件：`src/api/ei-web/common.js`, `src/api/ei-web/investMeeting.js`, `src/api/jincai/fundPlat/apiServer.js`
- `POST /commTvoters/update` | 接口名：`人员投票,或者代投` | 函数：`commTvoteMagUpdate` | API文件：`src/api/ei-web/common.js:102` | 来源组件：`src/api/ei-web/common.js`、`src/api/ei-web/investMeeting.js`、`src/api/jincai/fundPlat/apiServer.js`

### 投资基金三会事项信息/重大事项
- 组件文件：`src/api/ei-web/common.js`, `src/api/zijijin/index.js`
- `POST /threeMeeting/updateFlow` | 接口名：`流程中更新` | 函数：`threeMeetingUpdateFlow` | API文件：`src/api/ei-web/common.js:126` | 来源组件：`src/api/ei-web/common.js`
- `POST /threeMeeting/list` | 接口名：`投资基金三会事项信息/重大事项列表` | 函数：`threeMeetingList` | API文件：`src/api/zijijin/index.js:593` | 来源组件：`src/api/zijijin/index.js`
- `POST threeMeeting/add` | 接口名：`新增投资基金三会事项信息/重大事项` | 函数：`threeMeetingSave` | API文件：`src/api/zijijin/index.js:602` | 来源组件：`src/api/zijijin/index.js`
- `DELETE /threeMeeting/delete/${id}` | 接口名：`删除投资基金三会事项信息/重大事项` | 函数：`threeMeetingDelete` | API文件：`src/api/zijijin/index.js:611` | 来源组件：`src/api/zijijin/index.js`
- `GET /threeMeeting/detail/${id}` | 接口名：`获取投资基金三会事项信息/重大事项详情` | 函数：`threeMeetingDetail` | API文件：`src/api/zijijin/index.js:619` | 来源组件：`src/api/zijijin/index.js`
- `POST threeMeeting/threeMeetingQuery` | 接口名：`重大事项投资子基金综合查询` | 函数：`threeMeetingQuery` | API文件：`src/api/zijijin/index.js:697` | 来源组件：`src/api/zijijin/index.js`
- `POST threeMeeting/threeMeetingQueryExport` | 接口名：`重大事项投资子基金综合查询导出` | 函数：`threeMeetingQueryExport` | API文件：`src/api/zijijin/index.js:706` | 来源组件：`src/api/zijijin/index.js`

### 查询地区
- 组件文件：`src/api/ei-web/common.js`, `src/api/ei-web/inveManage.js`, `src/api/jincai/apiServer.js`
- `GET /location/getList` | 接口名：`查询地区拉款` | 函数：`queryLocation` | API文件：`src/api/ei-web/common.js:144` | 来源组件：`src/api/ei-web/common.js`、`src/api/ei-web/inveManage.js`、`src/api/jincai/apiServer.js`

### 流程中处理
- 组件文件：`src/api/ei-web/common.js`
- `POST /process/configuration` | 接口名：`流程开启配置` | 函数：`getBtns` | API文件：`src/api/ei-web/common.js:172` | 来源组件：`src/api/ei-web/common.js`

### 决策
- 组件文件：`src/api/ei-web/externalProj.js`, `src/api/project/index.js`, `src/api/zijijin/index.js`
- `POST /projDecision/list` | 接口名：`投资信息列表` | 函数：`decisionList` | API文件：`src/api/ei-web/externalProj.js:51` | 来源组件：`src/api/ei-web/externalProj.js`
- `POST /projDecision/add` | 接口名：`新增决策表` | 函数：`decisionAdd` | API文件：`src/api/ei-web/externalProj.js:58` | 来源组件：`src/api/ei-web/externalProj.js`、`src/api/project/index.js`、`src/api/zijijin/index.js`
- `GET /projDecision/detail/${id}` | 接口名：`获取决策表详情` | 函数：`decisionDetail` | API文件：`src/api/ei-web/externalProj.js:65` | 来源组件：`src/api/ei-web/externalProj.js`、`src/api/project/index.js`、`src/api/zijijin/index.js`
- `DELETE /projDecision/delete/${id}` | 接口名：`删除决策表` | 函数：`decisionDelete` | API文件：`src/api/ei-web/externalProj.js:71` | 来源组件：`src/api/ei-web/externalProj.js`、`src/api/zijijin/index.js`
- `GET /projDecision/sumInvestAmount` | 接口名：`累计已投金额` | 函数：`sumInvestAmount` | API文件：`src/api/ei-web/externalProj.js:77` | 来源组件：`src/api/ei-web/externalProj.js`

### 投资支付表（四合一）
- 组件文件：`src/api/ei-web/externalProj.js`, `src/api/ei-web/payment.js`, `src/api/ei-web/projPart.js`, `src/api/project/index.js`, `src/api/zijijin/index.js`
- `GET payment/getSumActualAmount` | 接口名：`我方本期实缴金额合计` | 函数：`getSumActualAmount` | API文件：`src/api/ei-web/externalProj.js:84` | 来源组件：`src/api/ei-web/externalProj.js`
- `POST /payment/list` | 接口名：`投资支付表（四合一）列表` | 函数：`list` | API文件：`src/api/ei-web/payment.js:3` | 来源组件：`src/api/ei-web/payment.js`、`src/api/project/index.js`、`src/api/zijijin/index.js`
- `GET /payment/detail/${id}` | 接口名：`获取投资支付表（四合一）详情` | 函数：`detail` | API文件：`src/api/ei-web/payment.js:19` | 来源组件：`src/api/ei-web/payment.js`、`src/api/project/index.js`、`src/api/zijijin/index.js`
- `DELETE /payment/delete/${id}` | 接口名：`删除投资支付表（四合一）` | 函数：`del` | API文件：`src/api/ei-web/payment.js:26` | 来源组件：`src/api/ei-web/payment.js`、`src/api/project/index.js`、`src/api/zijijin/index.js`
- `GET payment/detailFund/${id}` | 接口名：`基金/项目投资支付详情` | 函数：`paymentdetailFund` | API文件：`src/api/ei-web/projPart.js:99` | 来源组件：`src/api/ei-web/projPart.js`
- `POST payment/addFund` | 接口名：`投资支付新增` | 函数：`paymentaddFund` | API文件：`src/api/ei-web/projPart.js:1195` | 来源组件：`src/api/ei-web/projPart.js`
- `POST payment/addProj` | 接口名：`投资支付新增` | 函数：`paymentaddProj` | API文件：`src/api/ei-web/projPart.js:1202` | 来源组件：`src/api/ei-web/projPart.js`
- `GET payment/contractInitDetail` | 接口名：`新增基金详情-出资初始化数据` | 函数：`contractInitDetail` | API文件：`src/api/ei-web/projPart.js:1209` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /payment/contractDetail/${projld}` | 接口名：`获取最新一条协议的明细` | 函数：`paymentcontractDetail` | API文件：`src/api/project/index.js:176` | 来源组件：`src/api/project/index.js`
- `POST /payment/getAccounts` | 接口名：`获取项目主体资金确认` | 函数：`paymentgetAccounts` | API文件：`src/api/project/index.js:182` | 来源组件：`src/api/project/index.js`
- `POST /payment/listFund` | 接口名：`基金投资支付列表` | 函数：`paymentlistFund` | API文件：`src/api/zijijin/index.js:183` | 来源组件：`src/api/zijijin/index.js`
- `POST /payment/listProj` | 接口名：`基金投资支付列表` | 函数：`paymentlistProj` | API文件：`src/api/zijijin/index.js:191` | 来源组件：`src/api/zijijin/index.js`

### 退出执行
- 组件文件：`src/api/ei-web/externalProj.js`, `src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `POST /projReceiptQuit/projRecoveryList` | 接口名：`退出执行列表` | 函数：`projRecoveryList` | API文件：`src/api/ei-web/externalProj.js:91` | 来源组件：`src/api/ei-web/externalProj.js`
- `POST /projReceiptQuit/addProjRecovery` | 接口名：`外部新增项目回收款` | 函数：`addProjRecovery` | API文件：`src/api/ei-web/externalProj.js:98` | 来源组件：`src/api/ei-web/externalProj.js`
- `GET /projReceiptQuit/getProjRecoveryDetail/${id}` | 接口名：`外部项目回收款详情` | 函数：`getProjRecoveryDetail` | API文件：`src/api/ei-web/externalProj.js:105` | 来源组件：`src/api/ei-web/externalProj.js`
- `GET /projReceiptQuit/delete/${id}` | 接口名：`根据url的id来删除退出执行详细信息` | 函数：`delProjRecovery` | API文件：`src/api/ei-web/externalProj.js:111` | 来源组件：`src/api/ei-web/externalProj.js`、`src/api/zijijin/index.js`
- `GET /projReceiptQuit/sumAmount` | 接口名：`金额合计` | 函数：`sumAmount` | API文件：`src/api/ei-web/externalProj.js:118` | 来源组件：`src/api/ei-web/externalProj.js`
- `GET /projReceiptQuit/detail/${id}` | 接口名：`获取退出执行详细信息` | 函数：`projReceiptQuitdetail` | API文件：`src/api/ei-web/projPart.js:1327` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /projReceiptQuit/getInveAmount` | 接口名：`获取投资金额（万元）` | 函数：`projReceiptQuitgetInveAmount` | API文件：`src/api/ei-web/projPart.js:1333` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /projReceiptQuit/save` | 接口名：`保存退出执行` | 函数：`projReceiptQuitsave` | API文件：`src/api/ei-web/projPart.js:1359` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /projReceiptQuit/list` | 接口名：`退出执行列表` | 函数：`projReceiptQuitlist` | API文件：`src/api/zijijin/index.js:298` | 来源组件：`src/api/zijijin/index.js`

### 项目估值
- 组件文件：`src/api/ei-web/externalProj.js`, `src/api/ei-web/taskFill.js`, `src/api/eid-web/request.js`, `src/api/jincai/apiServer.js`, `src/api/mujijin/index.js`
- `GET /projValuation/projValuationList` | 接口名：`项目定期估值列表` | 函数：`projValuationList` | API文件：`src/api/ei-web/externalProj.js:125` | 来源组件：`src/api/ei-web/externalProj.js`、`src/api/jincai/apiServer.js`、`src/api/mujijin/index.js`
- `GET /projValuation/objectValuationList` | 接口名：`投后列表` | 函数：`objectValuationPage` | API文件：`src/api/ei-web/externalProj.js:132` | 来源组件：`src/api/ei-web/externalProj.js`
- `DELETE /projValuation/delete/${id}` | 接口名：`定期估值删除` | 函数：`projValuationDel` | API文件：`src/api/ei-web/externalProj.js:140` | 来源组件：`src/api/ei-web/externalProj.js`、`src/api/mujijin/index.js`
- `GET /projValuation/projReceiptQuit/getInitInfo` | 接口名：`外部项目回收款详情` | 函数：`getInitInfo` | API文件：`src/api/ei-web/externalProj.js:146` | 来源组件：`src/api/ei-web/externalProj.js`
- `GET /projValuation/projReceiptQuit/getAfterInitInfo` | 接口名：`内部项目回收款详情` | 函数：`getAfterInitInfo` | API文件：`src/api/ei-web/externalProj.js:154` | 来源组件：`src/api/ei-web/externalProj.js`
- `POST /projValuation/add` | 接口名：`新增项目估值接口` | 函数：`projValuationAdd` | API文件：`src/api/ei-web/externalProj.js:161` | 来源组件：`src/api/ei-web/externalProj.js`、`src/api/jincai/apiServer.js`、`src/api/mujijin/index.js`
- `POST /projValuation/update/${pkId}` | 接口名：`修改` | 函数：`projValuationUpdate` | API文件：`src/api/ei-web/externalProj.js:168` | 来源组件：`src/api/ei-web/externalProj.js`、`src/api/jincai/apiServer.js`、`src/api/mujijin/index.js`
- `GET /projValuation/detainfo/${pkId}` | 接口名：`详情` | 函数：`projValuationDetail` | API文件：`src/api/ei-web/externalProj.js:175` | 来源组件：`src/api/ei-web/externalProj.js`、`src/api/eid-web/request.js`、`src/api/jincai/apiServer.js`、`src/api/mujijin/index.js`
- `POST /projValuation/getProjInfo` | 接口名：`任务填报定期估值数据获取` | 函数：`getProjInfo` | API文件：`src/api/ei-web/taskFill.js:29` | 来源组件：`src/api/ei-web/taskFill.js`
- `POST ${api.urlApi}projValuation/deleteByIds` | 接口名：`删除` | 函数：`projValuationDel` | API文件：`src/api/jincai/apiServer.js:997` | 来源组件：`src/api/jincai/apiServer.js`、`src/api/mujijin/index.js`

### 定期分析报告
- 组件文件：`src/api/ei-web/externalProj.js`, `src/api/jincai/apiServer.js`, `src/api/jincai/fundPlat/apiServer.js`, `src/api/mujijin/index.js`, `src/api/zijijin/index.js`
- `GET /epValueRpt/list` | 接口名：`定期分析报告分页` | 函数：`epValuRptList` | API文件：`src/api/ei-web/externalProj.js:181` | 来源组件：`src/api/ei-web/externalProj.js`、`src/api/jincai/apiServer.js`、`src/api/jincai/fundPlat/apiServer.js`、`src/api/mujijin/index.js`
- `POST /epValueRpt/add` | 接口名：`保存定期分析报告` | 函数：`saveEpValuRptInfo` | API文件：`src/api/ei-web/externalProj.js:188` | 来源组件：`src/api/ei-web/externalProj.js`、`src/api/jincai/apiServer.js`、`src/api/jincai/fundPlat/apiServer.js`、`src/api/mujijin/index.js`
- `POST /epValueRpt/delete/${id}` | 接口名：`删除定期分析报告` | 函数：`deleteEpValuRpt` | API文件：`src/api/ei-web/externalProj.js:195` | 来源组件：`src/api/ei-web/externalProj.js`、`src/api/jincai/apiServer.js`、`src/api/mujijin/index.js`
- `GET ${api.urlApi}epValueRpt/detail/${params.pkId}` | 接口名：`定期分析报告详细信息` | 函数：`epValuRptDetail` | API文件：`src/api/jincai/apiServer.js:958` | 来源组件：`src/api/jincai/apiServer.js`、`src/api/mujijin/index.js`
- `POST epValueRpt/rptQuery` | 接口名：`定期分析报告投资子基金综合查询` | 函数：`rptQuery` | API文件：`src/api/zijijin/index.js:679` | 来源组件：`src/api/zijijin/index.js`
- `POST epValueRpt/rptQueryExport` | 接口名：`定期分析报告综合查询投资子基金导出` | 函数：`rptQueryExport` | API文件：`src/api/zijijin/index.js:687` | 来源组件：`src/api/zijijin/index.js`

### 基金投决会
- 组件文件：`src/api/ei-web/fundDetail.js`, `src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `GET /invcom/list?fundId=${fundId}` | 接口名：`基金投委会表列表` | 函数：`fundDetailInnerList` | API文件：`src/api/ei-web/fundDetail.js:12` | 来源组件：`src/api/ei-web/fundDetail.js`
- `DELETE /fundinvcom/delete/${ids.ids}` | 接口名：`删除内部机构` | 函数：`deleteFundIncom` | API文件：`src/api/ei-web/fundDetail.js:20` | 来源组件：`src/api/ei-web/fundDetail.js`
- `POST /invcom/add` | 接口名：`新增基金投委会表` | 函数：`invcomadd` | API文件：`src/api/ei-web/projPart.js:1267` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /invcom/updatePerson` | 接口名：`更新内部机构人员接口` | 函数：`invcomupdatePerson` | API文件：`src/api/ei-web/projPart.js:1274` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /invcom/getPerson/${id}` | 接口名：`投委会人员` | 函数：`invcomgetPerson` | API文件：`src/api/ei-web/projPart.js:1719` | 来源组件：`src/api/ei-web/projPart.js`
- `DELETE /fundinvcom/deletePerson/${id}` | 接口名：`删除基金投委会人员` | 函数：`fundinvcomdeletePerson` | API文件：`src/api/ei-web/projPart.js:1725` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/addInveMeeting` | 接口名：`保存投委会` | 函数：`meetingDetailaddInveMeeting` | API文件：`src/api/ei-web/projPart.js:1281` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/inveMeetinglist` | 接口名：`投委会列表` | 函数：`meetingDetailinveMeetinglist` | API文件：`src/api/zijijin/index.js:249` | 来源组件：`src/api/zijijin/index.js`

### 预审会
- 组件文件：`src/api/ei-web/fundDetail.js`, `src/api/ei-web/projPart.js`
- `POST /meetingDetail/addFundInvestmentMeeting` | 接口名：`基金投委会` | 函数：`addFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:65` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /meetingDetail/pageFundInvestmentMeeting` | 接口名：`基金投委会分页` | 函数：`pageFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:73` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /meetingDetail/detailFundInvestmentMeeting` | 接口名：`基金投委会详情` | 函数：`detailFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:81` | 来源组件：`src/api/ei-web/fundDetail.js`
- `DELETE /meetingDetail/deleteFundInvestmentMeeting` | 接口名：`删除基金投委会` | 函数：`deleteFundInvestmentMeeting` | API文件：`src/api/ei-web/fundDetail.js:89` | 来源组件：`src/api/ei-web/fundDetail.js`
- `POST /meetingDetail/addPartyMeeting` | 接口名：`保存党委会` | 函数：`addCpMeeting` | API文件：`src/api/ei-web/projPart.js:1037` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /meetingDetail/partyMeetingPage` | 接口名：`党委会分页` | 函数：`partyMeetinglist` | API文件：`src/api/ei-web/projPart.js:1061` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /meetingDetail/detailPartyMeetResolution?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}` | 接口名：`党委会详情` | 函数：`detailPartyMeetResolution` | API文件：`src/api/ei-web/projPart.js:1084` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/addPreMeeting` | 接口名：`保存预审会` | 函数：`meetingDetailaddPreMeeting` | API文件：`src/api/ei-web/projPart.js:1112` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/preMeetinglist` | 接口名：`预审会列表` | 函数：`meetingDetailpreMeetinglist` | API文件：`src/api/ei-web/projPart.js:1399` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /meetingDetail/deletePreMeeting/${id}` | 接口名：`删除预审会议` | 函数：`meetingDetaildeletePreMeeting` | API文件：`src/api/ei-web/projPart.js:1406` | 来源组件：`src/api/ei-web/projPart.js`

### 基金定期报告
- 组件文件：`src/api/ei-web/fundDetail.js`, `src/api/ei-web/integratedQuery.js`, `src/api/eid-web/request.js`, `src/api/jincai/apiServer.js`
- `GET fundAnalysisReportList` | 接口名：`基金定期报告列表` | 函数：`fundAnalysisReportList` | API文件：`src/api/ei-web/fundDetail.js:161` | 来源组件：`src/api/ei-web/fundDetail.js`、`src/api/ei-web/integratedQuery.js`、`src/api/jincai/apiServer.js`
- `GET /report/getReportList` | 接口名：`基金定期报告列表` | 函数：`getReportList` | API文件：`src/api/eid-web/request.js:362` | 来源组件：`src/api/eid-web/request.js`
- `POST /fundAnalysisReport/save` | 接口名：`基金分析报告新增` | 函数：`fundAnalysisReportSave` | API文件：`src/api/eid-web/request.js:370` | 来源组件：`src/api/eid-web/request.js`
- `GET /getReportDetail/${params.id}` | 接口名：`基金分析报告详细信息` | 函数：`getReportDetail` | API文件：`src/api/eid-web/request.js:378` | 来源组件：`src/api/eid-web/request.js`
- `GET /fundAnalysisReport/delete/${params.id}` | 接口名：`删除` | 函数：`fundAnalysisReportDel` | API文件：`src/api/eid-web/request.js:386` | 来源组件：`src/api/eid-web/request.js`、`src/api/jincai/apiServer.js`
- `POST ${api.urlApi}fundAnalysisReport/update/${params.rptId}` | 接口名：`基金分析报告修改` | 函数：`fundAnalysisReportUpdate` | API文件：`src/api/jincai/apiServer.js:70` | 来源组件：`src/api/jincai/apiServer.js`
- `POST ${api.urlApi}fundAnalysisReport/add` | 接口名：`基金分析报告新增` | 函数：`fundAnalysisReport` | API文件：`src/api/jincai/apiServer.js:476` | 来源组件：`src/api/jincai/apiServer.js`

### 基金业绩
- 组件文件：`src/api/ei-web/fundDetail.js`
- `POST /performance/list` | 接口名：`基金业绩列表` | 函数：`performanceList` | API文件：`src/api/ei-web/fundDetail.js:323` | 来源组件：`src/api/ei-web/fundDetail.js`
- `POST /performance/add` | 接口名：`新增基金业绩` | 函数：`performanceAdd` | API文件：`src/api/ei-web/fundDetail.js:331` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /performance/detail/${id}` | 接口名：`获取基金业绩详情` | 函数：`performanceDetail` | API文件：`src/api/ei-web/fundDetail.js:339` | 来源组件：`src/api/ei-web/fundDetail.js`
- `DELETE /performance/delete/${id}` | 接口名：`删除基金业绩` | 函数：`performanceDelete` | API文件：`src/api/ei-web/fundDetail.js:346` | 来源组件：`src/api/ei-web/fundDetail.js`
- `GET /performance/init/?fundId=${params.id}&baseDate=${params.baseDate}` | 接口名：`获取基金业绩回收金额和投资金额` | 函数：`performanceInit` | API文件：`src/api/ei-web/fundDetail.js:353` | 来源组件：`src/api/ei-web/fundDetail.js`
- `POST /performance/chart` | 接口名：`基金业绩图表` | 函数：`performanceChart` | API文件：`src/api/ei-web/fundDetail.js:360` | 来源组件：`src/api/ei-web/fundDetail.js`

### 信息披露
- 组件文件：`src/api/ei-web/infoDisclosure.js`
- `POST /disclosure/list` | 接口名：`信息披露列表` | 函数：`projInfoDisclosureList` | API文件：`src/api/ei-web/infoDisclosure.js:4` | 来源组件：`src/api/ei-web/infoDisclosure.js`
- `PUT /disclosure/uploderFinal` | 接口名：`上传终版文件` | 函数：`disclosureUpload` | API文件：`src/api/ei-web/infoDisclosure.js:42` | 来源组件：`src/api/ei-web/infoDisclosure.js`
- `GET /disclosure/reloadSeasonReport` | 接口名：`重新生成基金业协会季度模板` | 函数：`reportOne` | API文件：`src/api/ei-web/infoDisclosure.js:50` | 来源组件：`src/api/ei-web/infoDisclosure.js`
- `GET /disclosure/reloadYearReport` | 接口名：`重新生成每年度基金信披露报告` | 函数：`reportTwo` | API文件：`src/api/ei-web/infoDisclosure.js:58` | 来源组件：`src/api/ei-web/infoDisclosure.js`
- `GET /disclosure/reloadHalfYearReport` | 接口名：`重新生成每半年度基金信披模板` | 函数：`reportThree` | API文件：`src/api/ei-web/infoDisclosure.js:66` | 来源组件：`src/api/ei-web/infoDisclosure.js`
- `GET /disclosure/reloadQuarterlyReport` | 接口名：`重新生成季度信息披露报告` | 函数：`reportFive` | API文件：`src/api/ei-web/infoDisclosure.js:74` | 来源组件：`src/api/ei-web/infoDisclosure.js`

### 查询出资人接口
- 组件文件：`src/api/ei-web/inveManage.js`, `src/api/eid-web/request.js`, `src/api/jincai/apiServer.js`, `src/api/jincai/fundPlat/apiServer.js`, `src/api/mujijin/index.js`
- `GET /inveInfo/inveInfoList` | 接口名：`出资人信息列表` | 函数：`inveInfoList` | API文件：`src/api/ei-web/inveManage.js:4` | 来源组件：`src/api/ei-web/inveManage.js`、`src/api/jincai/apiServer.js`、`src/api/jincai/fundPlat/apiServer.js`
- `GET /inveInfo/detail/${params.investorId}` | 接口名：`查询出资人详情` | 函数：`inveInfoDetail` | API文件：`src/api/ei-web/inveManage.js:12` | 来源组件：`src/api/ei-web/inveManage.js`、`src/api/jincai/apiServer.js`
- `POST /inveInfo/add` | 接口名：`新增出资人信息` | 函数：`inveInfoAdd` | API文件：`src/api/ei-web/inveManage.js:19` | 来源组件：`src/api/ei-web/inveManage.js`、`src/api/jincai/apiServer.js`
- `POST /inveInfo/update/${data.investorId}` | 接口名：`修改出资人信息` | 函数：`inveInfoUpdate` | API文件：`src/api/ei-web/inveManage.js:27` | 来源组件：`src/api/ei-web/inveManage.js`、`src/api/jincai/apiServer.js`
- `POST /inveInfo/delate/${data.investorId}` | 接口名：`删除出资人信息` | 函数：`inveInfoDel` | API文件：`src/api/ei-web/inveManage.js:35` | 来源组件：`src/api/ei-web/inveManage.js`
- `POST /inveInfo/check` | 接口名：`检查出资人是否存在` | 函数：`inveInfoCheck` | API文件：`src/api/ei-web/inveManage.js:48` | 来源组件：`src/api/ei-web/inveManage.js`、`src/api/jincai/apiServer.js`
- `GET /inveInfo/getList` | 接口名：`查询出资人接口下拉框` | 函数：`inveInfoList` | API文件：`src/api/eid-web/request.js:121` | 来源组件：`src/api/eid-web/request.js`、`src/api/jincai/apiServer.js`、`src/api/mujijin/index.js`

### 协议关键条款及协议执行情况
- 组件文件：`src/api/ei-web/inveSituation.js`
- `GET /contractOther/list` | 接口名：`协议关键条款及协议执行情况列表` | 函数：`contractOtherList` | API文件：`src/api/ei-web/inveSituation.js:4` | 来源组件：`src/api/ei-web/inveSituation.js`
- `GET /contractOther/afterlist` | 接口名：`投资协议执行情况 -列表` | 函数：`contractOtherAfterlist` | API文件：`src/api/ei-web/inveSituation.js:13` | 来源组件：`src/api/ei-web/inveSituation.js`
- `POST /contractOther/add` | 接口名：`新增协议关键条款及协议执行情况` | 函数：`contractOtherAdd` | API文件：`src/api/ei-web/inveSituation.js:21` | 来源组件：`src/api/ei-web/inveSituation.js`
- `POST /contractOther/update` | 接口名：`新增协议关键条款及协议执行情况` | 函数：`contractOtherUpdate` | API文件：`src/api/ei-web/inveSituation.js:30` | 来源组件：`src/api/ei-web/inveSituation.js`
- `DELETE /contractOther/delete/${id}` | 接口名：`删除协议关键条款` | 函数：`contractOtherDel` | API文件：`src/api/ei-web/inveSituation.js:38` | 来源组件：`src/api/ei-web/inveSituation.js`
- `GET /contractOther/detail/${id}` | 接口名：`获取详情` | 函数：`contractOtherDetail` | API文件：`src/api/ei-web/inveSituation.js:44` | 来源组件：`src/api/ei-web/inveSituation.js`
- `POST /contractOther/check` | 接口名：`检查出资人是否存在` | 函数：`contractOtherCheck` | API文件：`src/api/ei-web/inveSituation.js:51` | 来源组件：`src/api/ei-web/inveSituation.js`

### 尽调机构
- 组件文件：`src/api/ei-web/partnerInstitutions.js`, `src/api/ei-web/surveyPlan.js`, `src/api/jincai/basicManagement/apiServer.js`
- `POST /cooOrg/list` | 接口名：`尽调机构列表` | 函数：`cooOrgList` | API文件：`src/api/ei-web/partnerInstitutions.js:3` | 来源组件：`src/api/ei-web/partnerInstitutions.js`、`src/api/ei-web/surveyPlan.js`
- `POST /cooOrg/add` | 接口名：`新增合作方机构库` | 函数：`cooOrgAdd` | API文件：`src/api/ei-web/partnerInstitutions.js:11` | 来源组件：`src/api/ei-web/partnerInstitutions.js`、`src/api/jincai/basicManagement/apiServer.js`
- `POST /cooOrg/update` | 接口名：`更新合作方机构库` | 函数：`cooOrgUpdate` | API文件：`src/api/ei-web/partnerInstitutions.js:20` | 来源组件：`src/api/ei-web/partnerInstitutions.js`、`src/api/jincai/basicManagement/apiServer.js`
- `GET /cooOrg/detail` | 接口名：`获取合作方机构库详细信息` | 函数：`cooOrgDetail` | API文件：`src/api/ei-web/partnerInstitutions.js:28` | 来源组件：`src/api/ei-web/partnerInstitutions.js`
- `GET /cooOrg/delete` | 接口名：`删除合作方机构库` | 函数：`cooOrgDel` | API文件：`src/api/ei-web/partnerInstitutions.js:36` | 来源组件：`src/api/ei-web/partnerInstitutions.js`、`src/api/jincai/basicManagement/apiServer.js`
- `GET ${api.urlApi}cooOrg/list` | 接口名：`尽调机构列表` | 函数：`cooOrgList` | API文件：`src/api/jincai/basicManagement/apiServer.js:139` | 来源组件：`src/api/jincai/basicManagement/apiServer.js`

### 委派人员管理
- 组件文件：`src/api/ei-web/perform.js`, `src/api/ei-web/personnelAssignment.js`, `src/api/ei-web/statisticalAnalysis.js`
- `GET /dispatchReport/list` | 接口名：`人员委派数据表列表` | 函数：`dispatchReportList` | API文件：`src/api/ei-web/perform.js:3` | 来源组件：`src/api/ei-web/perform.js`
- `POST /dispatchReport/add` | 接口名：`新增人员委派数据表` | 函数：`dispatchReportAdd` | API文件：`src/api/ei-web/perform.js:11` | 来源组件：`src/api/ei-web/perform.js`
- `GET /dispatchReport/detail/${id}` | 接口名：`获取人员委派数据表详情` | 函数：`dispatchReportDetail` | API文件：`src/api/ei-web/perform.js:27` | 来源组件：`src/api/ei-web/perform.js`
- `DELETE /dispatchReport/delete/${id}` | 接口名：`删除人员委派数据表` | 函数：`dispatchReportDelete` | API文件：`src/api/ei-web/perform.js:34` | 来源组件：`src/api/ei-web/perform.js`
- `GET /dispatch/selectEntByDispatchUserId` | 接口名：`根据派遣用户ID查询企业` | 函数：`selectEntByDispatchUserId` | API文件：`src/api/ei-web/perform.js:41` | 来源组件：`src/api/ei-web/perform.js`
- `GET /dispatch/selectPostByEntId` | 接口名：`根据派遣人员和企业ID获取岗位信息` | 函数：`selectPostByEntId` | API文件：`src/api/ei-web/perform.js:49` | 来源组件：`src/api/ei-web/perform.js`
- `GET /dispatch/selectDispatchYearByPostType` | 接口名：`根据人员、企业、岗位获取派遣年度信息` | 函数：`selectDispatchYearByPostType` | API文件：`src/api/ei-web/perform.js:57` | 来源组件：`src/api/ei-web/perform.js`
- `GET /dispatch/selectDispatchSessionByYear` | 接口名：`根据人员、企业、岗位、年度获取界数信息` | 函数：`selectDispatchSessionByYear` | API文件：`src/api/ei-web/perform.js:65` | 来源组件：`src/api/ei-web/perform.js`
- `POST /dispatch/add` | 接口名：`新增人员委派数据表` | 函数：`dispatchAdd` | API文件：`src/api/ei-web/personnelAssignment.js:4` | 来源组件：`src/api/ei-web/personnelAssignment.js`、`src/api/ei-web/statisticalAnalysis.js`
- `POST /dispatch/update` | 接口名：`修改人员委派数据表` | 函数：`dispatchUpdate` | API文件：`src/api/ei-web/personnelAssignment.js:13` | 来源组件：`src/api/ei-web/personnelAssignment.js`
- `DELETE /dispatch/delete/${id}` | 接口名：`删除人员委派数据表` | 函数：`dispatchDelete` | API文件：`src/api/ei-web/personnelAssignment.js:21` | 来源组件：`src/api/ei-web/personnelAssignment.js`
- `GET /dispatch/list` | 接口名：`人员委派数据表列表` | 函数：`dispatchList` | API文件：`src/api/ei-web/personnelAssignment.js:28` | 来源组件：`src/api/ei-web/personnelAssignment.js`
- `GET /dispatch/detail/${id}` | 接口名：`获取人员委派数据表详情` | 函数：`dispatchDetail` | API文件：`src/api/ei-web/personnelAssignment.js:36` | 来源组件：`src/api/ei-web/personnelAssignment.js`

### 项目里程碑事件
- 组件文件：`src/api/ei-web/personnelAssignment.js`
- `POST /mileStone/list` | 接口名：`项目里程碑事件表列表` | 函数：`milestoneList` | API文件：`src/api/ei-web/personnelAssignment.js:43` | 来源组件：`src/api/ei-web/personnelAssignment.js`
- `POST /mileStone/add` | 接口名：`新增项目里程碑事件表` | 函数：`milestoneAdd` | API文件：`src/api/ei-web/personnelAssignment.js:51` | 来源组件：`src/api/ei-web/personnelAssignment.js`
- `GET /mileStone/detail/${id}` | 接口名：`获取项目里程碑事件表详情` | 函数：`milestoneDetail` | API文件：`src/api/ei-web/personnelAssignment.js:59` | 来源组件：`src/api/ei-web/personnelAssignment.js`
- `DELETE /mileStone/delete/${id}` | 接口名：`删除项目里程碑事件表` | 函数：`milestoneDelete` | API文件：`src/api/ei-web/personnelAssignment.js:66` | 来源组件：`src/api/ei-web/personnelAssignment.js`

### 所属行业口
- 组件文件：`src/api/ei-web/projAppInfo.js`, `src/api/ei-web/resourcePool.js`, `src/api/home.js`, `src/api/report.js`, `src/api/zijijin/index.js`
- `GET /commtGics/selectGicsListInfo` | 接口名：`获取所属行业` | 函数：`selectGicsListInfo` | API文件：`src/api/ei-web/projAppInfo.js:18` | 来源组件：`src/api/ei-web/projAppInfo.js`、`src/api/ei-web/resourcePool.js`、`src/api/home.js`、`src/api/report.js`、`src/api/zijijin/index.js`

### 内审会
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `GET /meetingDetail/getFirstInnerMeeting/${projId}` | 接口名：`内审会首次内审` | 函数：`meetingDetailgetFirstInnerMeeting` | API文件：`src/api/ei-web/projPart.js:45` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/addInnerMeeting` | 接口名：`保存内审会` | 函数：`meetingDetailaddInnerMeeting` | API文件：`src/api/ei-web/projPart.js:1139` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/innerMeetinglist` | 接口名：`内审会列表` | 函数：`meetingDetailinnerMeetinglist` | API文件：`src/api/zijijin/index.js:121` | 来源组件：`src/api/zijijin/index.js`
- `GET /meetingDetail/deleteInnerMeeting/${id}` | 接口名：`删除内审会议` | 函数：`meetingDetaildeleteInnerMeeting` | API文件：`src/api/zijijin/index.js:378` | 来源组件：`src/api/zijijin/index.js`

### 投委会意见反馈
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `POST /inveMeetingOpinion/add` | 接口名：`保存投委会意见反馈` | 函数：`inveMeetingOpinionadd` | API文件：`src/api/ei-web/projPart.js:64` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /inveMeetingOpinionAfter/add` | 接口名：`保存投委会意见反馈` | 函数：`inveMeetingOpinionaddAfter` | API文件：`src/api/ei-web/projPart.js:71` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /inveMeetingOpinion/detail?id=${id}&projId=${projId}&inveId=${inveId}&inveName=${inveName}&entId=${entId}&termsType=${termsType}` | 接口名：`获取投委会意见反馈详细信息` | 函数：`inveMeetingOpiniondetail` | API文件：`src/api/ei-web/projPart.js:219` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /inveMeetingOpinionAfter/detail?id=${id}&projId=${projId}&inveId=${inveId}&inveName=${inveName}&entId=${entId}&termsType=${termsType}` | 接口名：`获取投委会意见反馈详细信息` | 函数：`inveMeetingOpiniondetailAfter` | API文件：`src/api/ei-web/projPart.js:225` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /inveMeetingOpinion/list` | 接口名：`投委会意见反馈列表` | 函数：`inveMeetingOpinionlist` | API文件：`src/api/zijijin/index.js:333` | 来源组件：`src/api/zijijin/index.js`
- `POST /inveMeetingOpinionAfter/list` | 接口名：`投委会意见反馈列表` | 函数：`inveMeetingOpinionlistAfter` | API文件：`src/api/zijijin/index.js:340` | 来源组件：`src/api/zijijin/index.js`
- `GET /inveMeetingOpinionAfter/delete/${id}` | 接口名：`删除投委会意见反馈` | 函数：`inveMeetingOpiniondeleteAfter` | API文件：`src/api/zijijin/index.js:474` | 来源组件：`src/api/zijijin/index.js`
- `GET /inveMeetingOpinion/delete/${id}` | 接口名：`删除投委会意见反馈` | 函数：`inveMeetingOpiniondelete` | API文件：`src/api/zijijin/index.js:480` | 来源组件：`src/api/zijijin/index.js`

### 基金基本信息
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/mujijin/index.js`, `src/api/project/index.js`, `src/api/zijijin/index.js`
- `GET /fundInfo/cashRegister/${id}` | 接口名：`获取基金现金流登记详细信息` | 函数：`fundInfocashRegister` | API文件：`src/api/ei-web/projPart.js:145` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /fundInfo/saveCashRegister` | 接口名：`基金现金流登记保存` | 函数：`fundInfosaveCashRegister` | API文件：`src/api/ei-web/projPart.js:1763` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /fundInfo/list` | 接口名：`基金信息列表` | 函数：`fundInfoList` | API文件：`src/api/mujijin/index.js:12` | 来源组件：`src/api/mujijin/index.js`、`src/api/project/index.js`
- `POST /fundInfo/allFundList` | 接口名：`基金信息列表` | 函数：`allFundList` | API文件：`src/api/mujijin/index.js:21` | 来源组件：`src/api/mujijin/index.js`
- `POST fundInfo/cashRegisterList` | 接口名：`基金现金流登记列表` | 函数：`fundInfocashRegisterList` | API文件：`src/api/mujijin/index.js:28` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/add` | 接口名：`新增基金信息` | 函数：`fundInfoSave` | API文件：`src/api/mujijin/index.js:71` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/addSubFund` | 接口名：`修改专项子基金` | 函数：`addSubFund` | API文件：`src/api/mujijin/index.js:79` | 来源组件：`src/api/mujijin/index.js`
- `GET /fundInfo/detail?fundId=${id}` | 接口名：`获取基金信息详情` | 函数：`fundInfoDetail` | API文件：`src/api/mujijin/index.js:87` | 来源组件：`src/api/mujijin/index.js`
- `POST /fundInfo/updateStatus` | 接口名：`更新基金状态` | 函数：`fundInfoupdateStatus` | API文件：`src/api/mujijin/index.js:102` | 来源组件：`src/api/mujijin/index.js`
- `GET fundInfo/getHeadInfo/${id}` | 接口名：`获取基金头部信息` | 函数：`fundHeadInfo` | API文件：`src/api/mujijin/index.js:303` | 来源组件：`src/api/mujijin/index.js`
- `DELETE /fundInfo/deleteInfo/${fundId}` | 接口名：`删除基金` | 函数：`fundDelete` | API文件：`src/api/project/index.js:262` | 来源组件：`src/api/project/index.js`
- `POST /fundInfo/subList` | 接口名：`子基金列表` | 函数：`fundInfoSubList` | API文件：`src/api/zijijin/index.js:11` | 来源组件：`src/api/zijijin/index.js`
- `GET /fundInfo/subDetail` | 接口名：`获取基金信息详情` | 函数：`childFundDetail` | API文件：`src/api/zijijin/index.js:37` | 来源组件：`src/api/zijijin/index.js`

### 基金管理费
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `GET /managementFee/detail/${id}` | 接口名：`获取基金管理费详情` | 函数：`managementFeedetail` | API文件：`src/api/ei-web/projPart.js:151` | 来源组件：`src/api/ei-web/projPart.js`
- `POST managementFee/add` | 接口名：`基金管理费新增` | 函数：`managementFeeadd` | API文件：`src/api/ei-web/projPart.js:1217` | 来源组件：`src/api/ei-web/projPart.js`
- `POST managementFee/list` | 接口名：`基金管理费列表` | 函数：`managementFeelist` | API文件：`src/api/zijijin/index.js:198` | 来源组件：`src/api/zijijin/index.js`
- `DELETE /managementFee/delete/${id}` | 接口名：`删除` | 函数：`managementFeedelete` | API文件：`src/api/zijijin/index.js:402` | 来源组件：`src/api/zijijin/index.js`

### 会议管理
- 组件文件：`src/api/ei-web/projPart.js`
- `GET /investMeeting/detail/?detailId=${detailId}&meetingId=${meetingId}` | 接口名：`会议管理获取详情` | 函数：`investMeetingdetail` | API文件：`src/api/ei-web/projPart.js:192` | 来源组件：`src/api/ei-web/projPart.js`
- `DELETE /investMeeting/delete/${id}` | 接口名：`会议管理删除` | 函数：`investMeetingDelete` | API文件：`src/api/ei-web/projPart.js:275` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /investMeeting/list` | 接口名：`会议管理列表` | 函数：`investMeetinglist` | API文件：`src/api/ei-web/projPart.js:808` | 来源组件：`src/api/ei-web/projPart.js`

### 股权投资项目审批
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `GET /meetingDetailTerms/detail?id=${id}&projId=${projId}` | 接口名：`获取股权投资项目审批详细信息` | 函数：`meetingDetailTermsdetail` | API文件：`src/api/ei-web/projPart.js:207` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetailTerms/add` | 接口名：`保存股权投资项目审批` | 函数：`meetingDetailTermsadd` | API文件：`src/api/ei-web/projPart.js:1419` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetailTerms/list` | 接口名：`股权投资项目审批列表` | 函数：`meetingDetailTermslist` | API文件：`src/api/zijijin/index.js:326` | 来源组件：`src/api/zijijin/index.js`
- `GET /meetingDetailTerms/delete/${id}` | 接口名：`删除股权投资项目审批` | 函数：`meetingDetailTermsdelete` | API文件：`src/api/zijijin/index.js:468` | 来源组件：`src/api/zijijin/index.js`

### 会议管理-会议结果-会议结果录入
- 组件文件：`src/api/ei-web/projPart.js`
- `GET /result/detailInfo` | 接口名：`获取会议管理-会议结果-会议结果录入详情` | 函数：`resultDetail` | API文件：`src/api/ei-web/projPart.js:244` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /investMeetingDetailResult/detail?detailId=${detailId}&meetingId=${meetingId}` | 接口名：`获取会议管理-会议结果-会议结果录入详情` | 函数：`meetingDetaildetail1` | API文件：`src/api/ei-web/projPart.js:258` | 来源组件：`src/api/ei-web/projPart.js`

### 项目投后调研
- 组件文件：`src/api/ei-web/projPart.js`
- `GET /projAfterResearch/list` | 接口名：`盈利预测列表` | 函数：`projAfterResearchList` | API文件：`src/api/ei-web/projPart.js:927` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /projAfterResearch/add` | 接口名：`新增盈利预测列表盈利预测` | 函数：`addProjAfterResearch` | API文件：`src/api/ei-web/projPart.js:936` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /projAfterResearch/update` | 接口名：`修改盈利预测列表盈利预测` | 函数：`updateProjAfterResearch` | API文件：`src/api/ei-web/projPart.js:945` | 来源组件：`src/api/ei-web/projPart.js`
- `DELETE /projAfterResearch/delete?id=${id}` | 接口名：`删除盈利预测列表盈利预测` | 函数：`deleteProjAfterResearch` | API文件：`src/api/ei-web/projPart.js:953` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /projAfterResearch/detail/${id}` | 接口名：`获取盈利预测列表盈利预测详情` | 函数：`detailProjAfterResearch` | API文件：`src/api/ei-web/projPart.js:960` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /projAfterResearch/check/${enteId}` | 接口名：`根据企业id判断是否存在预测信息` | 函数：`projAfterResearchCheck` | API文件：`src/api/ei-web/projPart.js:968` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /projAfterResearch/forecast/${enteId}` | 接口名：`获取项目预测信息` | 函数：`projAfterResearchForecast` | API文件：`src/api/ei-web/projPart.js:976` | 来源组件：`src/api/ei-web/projPart.js`

### 投后调研-经营指标
- 组件文件：`src/api/ei-web/projPart.js`
- `GET /projAfterBusinessIndicators/list` | 接口名：`投后调研-经营指标信息列表` | 函数：`projAfterBusinessIndicators` | API文件：`src/api/ei-web/projPart.js:991` | 来源组件：`src/api/ei-web/projPart.js`

### 现金流台账管理（三合一）
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/ei-web/resourcePool.js`, `src/api/jincai/apiServer.js`, `src/api/mujijin/index.js`
- `GET /projectRegister/listCost` | 接口名：`项目费用登记列表` | 函数：`projectRegisterList` | API文件：`src/api/ei-web/projPart.js:999` | 来源组件：`src/api/ei-web/projPart.js`
- `DELETE /projectRegister/delete/${id}` | 接口名：`删除项目费用登记` | 函数：`deleteProjectRegister` | API文件：`src/api/ei-web/projPart.js:1007` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /projectRegister/addCost` | 接口名：`项目费用登记新增` | 函数：`addCost` | API文件：`src/api/ei-web/projPart.js:1014` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /projectRegister/detail/${id}` | 接口名：`获取项目费用登记详情` | 函数：`detailProjectRegister` | API文件：`src/api/ei-web/projPart.js:1022` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /projectRegister/updateCost` | 接口名：`项目费用登记更新` | 函数：`updateProjectRegister` | API文件：`src/api/ei-web/projPart.js:1029` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /ledgerMag/fundCashFlowExport` | 接口名：`基金现金流汇总列表导出` | 函数：`ledgerMagfundCashFlowExport` | API文件：`src/api/ei-web/resourcePool.js:88` | 来源组件：`src/api/ei-web/resourcePool.js`
- `POST ledgerMag/projCashFlowExport` | 接口名：`项目现金流汇总列表导出` | 函数：`ledgerMagprojCashFlowExport` | API文件：`src/api/ei-web/resourcePool.js:99` | 来源组件：`src/api/ei-web/resourcePool.js`
- `POST ledgerMag/investCashFlowExport` | 接口名：`投资人现金流汇总列表导出` | 函数：`ledgerMaginvestCashFlowExport` | API文件：`src/api/ei-web/resourcePool.js:110` | 来源组件：`src/api/ei-web/resourcePool.js`
- `GET ${api.urlApi}ledgerMag/delete/${params.id}` | 接口名：`删除现金流台账管理（三合一）` | 函数：`cashFlowDel` | API文件：`src/api/jincai/apiServer.js:421` | 来源组件：`src/api/jincai/apiServer.js`
- `POST ledgerMag/fundCashFlow` | 接口名：`基金现金流汇总列表` | 函数：`ledgerMagfundCashFlow` | API文件：`src/api/mujijin/index.js:35` | 来源组件：`src/api/mujijin/index.js`
- `POST ledgerMag/projCashFlow` | 接口名：`项目现金流汇总列表` | 函数：`ledgerMagprojCashFlow` | API文件：`src/api/mujijin/index.js:49` | 来源组件：`src/api/mujijin/index.js`
- `POST ledgerMag/investCashFlow` | 接口名：`投资人现金流汇总列表` | 函数：`ledgerMaginvestCashFlow` | API文件：`src/api/mujijin/index.js:56` | 来源组件：`src/api/mujijin/index.js`
- `POST ledgerMag/delete/${id}` | 接口名：`删除现金流台账管理（三合一）` | 函数：`deleteCashFlowDetail` | API文件：`src/api/mujijin/index.js:152` | 来源组件：`src/api/mujijin/index.js`
- `GET projectRegister/ledgerMagChart/${params.enteId}` | 接口名：`现金流图表` | 函数：`ledgerMagAppChart` | API文件：`src/api/mujijin/index.js:169` | 来源组件：`src/api/mujijin/index.js`
- `DELETE /ledgerMag/delete/${id}` | 接口名：`删除现金流台账管理（三合一）` | 函数：`ledgerMagdelete` | API文件：`src/api/mujijin/index.js:317` | 来源组件：`src/api/mujijin/index.js`

### 流程中会议信息更新
- 组件文件：`src/api/ei-web/projPart.js`
- `POST /proceeeMeetingUpdate/add` | 接口名：`会议管理新增` | 函数：`proceeeMeetingUpdateadd` | API文件：`src/api/ei-web/projPart.js:1126` | 来源组件：`src/api/ei-web/projPart.js`

### 项目、基金尽调
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/ei-web/surveyPlan.js`
- `GET /surveyPlan/member/${id}` | 接口名：`项目尽调列表` | 函数：`surveyPlanmember` | API文件：`src/api/ei-web/projPart.js:1133` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /surveyPlan/list` | 接口名：`项目尽调列表` | 函数：`list` | API文件：`src/api/ei-web/surveyPlan.js:3` | 来源组件：`src/api/ei-web/surveyPlan.js`
- `GET /surveyPlan/detail/${id}` | 接口名：`获取项目尽调详情` | 函数：`detail` | API文件：`src/api/ei-web/surveyPlan.js:11` | 来源组件：`src/api/ei-web/surveyPlan.js`
- `POST /surveyPlan/add` | 接口名：`项目尽调新增` | 函数：`add` | API文件：`src/api/ei-web/surveyPlan.js:18` | 来源组件：`src/api/ei-web/surveyPlan.js`
- `DELETE /surveyPlan/delete/${id}` | 接口名：`项目尽调删除` | 函数：`del` | API文件：`src/api/ei-web/surveyPlan.js:26` | 来源组件：`src/api/ei-web/surveyPlan.js`

### 基金清算和分配
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `POST /allocation/addAllocation` | 接口名：`新增基金分配` | 函数：`allocationaddAllocation` | API文件：`src/api/ei-web/projPart.js:1232` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /allocation/addLiquidation` | 接口名：`新增基金清算` | 函数：`allocationaddLiquidation` | API文件：`src/api/ei-web/projPart.js:1253` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /allocation/detailAllocation/${id}` | 接口名：`获取基金分配详情` | 函数：`allocationdetailAllocation` | API文件：`src/api/ei-web/projPart.js:1308` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /allocation/detailLiquidation/${id}` | 接口名：`获取基金清算详情` | 函数：`allocationdetailLiquidation` | API文件：`src/api/ei-web/projPart.js:1320` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /allocation/list` | 接口名：`基金分配列表` | 函数：`allocationlist` | API文件：`src/api/zijijin/index.js:212` | 来源组件：`src/api/zijijin/index.js`
- `DELETE /allocation/delete/${id}` | 接口名：`删除资金清算台账` | 函数：`allocationdelete` | API文件：`src/api/zijijin/index.js:408` | 来源组件：`src/api/zijijin/index.js`

### 投后投委会
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `POST /meetingDetail/addInveMeetingAfter` | 接口名：`保存投后投委会` | 函数：`meetingDetailaddInveMeetingAfter` | API文件：`src/api/ei-web/projPart.js:1295` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /meetingDetail/inveMeetingAfterlist` | 接口名：`投后投委会列表` | 函数：`meetingDetailinveMeetingAfterlist` | API文件：`src/api/zijijin/index.js:256` | 来源组件：`src/api/zijijin/index.js`
- `GET /meetingDetail/deleteInveMeetingAfter/${id}` | 接口名：`删除投后投委会议` | 函数：`meetingDetaildeleteInveMeetingAfter` | API文件：`src/api/zijijin/index.js:432` | 来源组件：`src/api/zijijin/index.js`

### 项目评级
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/zijijin/index.js`
- `GET /projGrade/detail/${id}` | 接口名：`获取项目评级详细信息` | 函数：`projGradedetail` | API文件：`src/api/ei-web/projPart.js:1340` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /projGrade/save` | 接口名：`保存项目评级` | 函数：`projGradesave` | API文件：`src/api/ei-web/projPart.js:1366` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /projGrade/list` | 接口名：`项目评级列表` | 函数：`projGradelist` | API文件：`src/api/zijijin/index.js:305` | 来源组件：`src/api/zijijin/index.js`
- `GET /projGrade/delete/${id}` | 接口名：`删除项目评级详细信息` | 函数：`projGradedetail` | API文件：`src/api/zijijin/index.js:456` | 来源组件：`src/api/zijijin/index.js`

### 基金注销
- 组件文件：`src/api/ei-web/projPart.js`, `src/api/project/index.js`
- `POST /projStop/save` | 接口名：`保存基金注销详细信息` | 函数：`projStopsave` | API文件：`src/api/ei-web/projPart.js:1373` | 来源组件：`src/api/ei-web/projPart.js`、`src/api/project/index.js`
- `GET /projStop/detail/${id}` | 接口名：`获取基金注销详细信息` | 函数：`projStopdetail` | API文件：`src/api/ei-web/projPart.js:1380` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /projStop/recover` | 接口名：`暂缓恢复` | 函数：`recoverStop` | API文件：`src/api/project/index.js:255` | 来源组件：`src/api/project/index.js`

### 企业人事信息
- 组件文件：`src/api/ei-web/projPart.js`
- `POST /employee/list` | 接口名：`企业人事信息表列表` | 函数：`employeelist` | API文件：`src/api/ei-web/projPart.js:1803` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /employee/add` | 接口名：`新增企业人事信息表` | 函数：`employeeadd` | API文件：`src/api/ei-web/projPart.js:1812` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /employee/detail/${id}` | 接口名：`获取企业人事信息表详情` | 函数：`employeedetail` | API文件：`src/api/ei-web/projPart.js:1819` | 来源组件：`src/api/ei-web/projPart.js`
- `DELETE /employee/delete/${id}` | 接口名：`删除企业人事信息表` | 函数：`employeeDelete` | API文件：`src/api/ei-web/projPart.js:1827` | 来源组件：`src/api/ei-web/projPart.js`

### 任务执行情况
- 组件文件：`src/api/ei-web/projPart.js`
- `GET /projectdebriefing/list` | 接口名：`任务执行情况列表` | 函数：`projProcessList` | API文件：`src/api/ei-web/projPart.js:1835` | 来源组件：`src/api/ei-web/projPart.js`
- `POST /projectdebriefing/add` | 接口名：`新增` | 函数：`projProcessAdd` | API文件：`src/api/ei-web/projPart.js:1844` | 来源组件：`src/api/ei-web/projPart.js`
- `GET /projectdebriefing/${id}` | 接口名：`获取详情` | 函数：`projProcessDetail` | API文件：`src/api/ei-web/projPart.js:1853` | 来源组件：`src/api/ei-web/projPart.js`
- `DELETE /projectdebriefing/delete/${id}` | 接口名：`删除` | 函数：`projProcessDel` | API文件：`src/api/ei-web/projPart.js:1860` | 来源组件：`src/api/ei-web/projPart.js`

### 项目返投信息
- 组件文件：`src/api/ei-web/reinvestment.js`, `src/api/ei-web/resourcePool.js`, `src/api/ei-web/taskFill.js`, `src/api/project/index.js`
- `POST /back/returnProjList` | 接口名：`项目返投信息表列表` | 函数：`returnProjList` | API文件：`src/api/ei-web/reinvestment.js:17` | 来源组件：`src/api/ei-web/reinvestment.js`
- `POST /back/addReturnProj` | 接口名：`新增返投项目` | 函数：`addReturnProj` | API文件：`src/api/ei-web/reinvestment.js:24` | 来源组件：`src/api/ei-web/reinvestment.js`
- `DELETE /back/delete/${id}` | 接口名：`删除项目返投信息表` | 函数：`delReturnProj` | API文件：`src/api/ei-web/reinvestment.js:31` | 来源组件：`src/api/ei-web/reinvestment.js`
- `GET /back/detail` | 接口名：`获取项目返投信息表详情` | 函数：`detailReturnProj` | API文件：`src/api/ei-web/reinvestment.js:37` | 来源组件：`src/api/ei-web/reinvestment.js`
- `POST /back/returnProjListExport` | 接口名：`返投项目列表导出` | 函数：`returnProjListExport` | API文件：`src/api/ei-web/reinvestment.js:44` | 来源组件：`src/api/ei-web/reinvestment.js`
- `POST /back/resourceListExport` | 接口名：`资源池列表导出` | 函数：`resourceListExport` | API文件：`src/api/ei-web/resourcePool.js:77` | 来源组件：`src/api/ei-web/resourcePool.js`
- `POST /back/resourceList` | 接口名：`资源池列表` | 函数：`BackListData` | API文件：`src/api/ei-web/resourcePool.js:148` | 来源组件：`src/api/ei-web/resourcePool.js`
- `POST /back/addResouce` | 接口名：`新增资源池` | 函数：`addResouce` | API文件：`src/api/ei-web/resourcePool.js:155` | 来源组件：`src/api/ei-web/resourcePool.js`
- `DELETE /back/deletePool/${id}` | 接口名：`资源池删除` | 函数：`deletePool` | API文件：`src/api/ei-web/resourcePool.js:162` | 来源组件：`src/api/ei-web/resourcePool.js`
- `POST /back/innovateFund` | 接口名：`项目出资主体列表` | 函数：`innovateFund` | API文件：`src/api/ei-web/resourcePool.js:168` | 来源组件：`src/api/ei-web/resourcePool.js`
- `POST /back/addPoolApply` | 接口名：`资源池入库申请` | 函数：`addPoolApply` | API文件：`src/api/ei-web/resourcePool.js:182` | 来源组件：`src/api/ei-web/resourcePool.js`
- `GET /back/returnProjFillList` | 接口名：`返投认定项目列表` | 函数：`returnProjFillList` | API文件：`src/api/ei-web/taskFill.js:49` | 来源组件：`src/api/ei-web/taskFill.js`
- `POST /back/preProjList` | 接口名：`投前项目列表` | 函数：`preProjList` | API文件：`src/api/project/index.js:11` | 来源组件：`src/api/project/index.js`
- `GET /back/projDetail` | 接口名：`项目详情` | 函数：`backProjDetail` | API文件：`src/api/project/index.js:68` | 来源组件：`src/api/project/index.js`

### 招商赋能
- 组件文件：`src/api/ei-web/reinvestment.js`
- `POST /event/list` | 接口名：`招商赋能数据表列表` | 函数：`eventList` | API文件：`src/api/ei-web/reinvestment.js:55` | 来源组件：`src/api/ei-web/reinvestment.js`
- `POST /event/add` | 接口名：`新增招商赋能数据表` | 函数：`eventAdd` | API文件：`src/api/ei-web/reinvestment.js:62` | 来源组件：`src/api/ei-web/reinvestment.js`
- `DELETE /event/delete/${id}` | 接口名：`删除招商赋能数据表` | 函数：`eventDel` | API文件：`src/api/ei-web/reinvestment.js:69` | 来源组件：`src/api/ei-web/reinvestment.js`

### 人才引进
- 组件文件：`src/api/ei-web/reinvestment.js`
- `POST /person/list` | 接口名：`人才引进数据表列表` | 函数：`personList` | API文件：`src/api/ei-web/reinvestment.js:75` | 来源组件：`src/api/ei-web/reinvestment.js`
- `POST /person/add` | 接口名：`新增人才引进数据表` | 函数：`personAdd` | API文件：`src/api/ei-web/reinvestment.js:82` | 来源组件：`src/api/ei-web/reinvestment.js`
- `DELETE /person/delete/${id}` | 接口名：`删除人才引进数据表` | 函数：`personDel` | API文件：`src/api/ei-web/reinvestment.js:89` | 来源组件：`src/api/ei-web/reinvestment.js`

### 创新基金统计分析
- 组件文件：`src/api/ei-web/reinvestment.js`, `src/api/ei-web/statisticalAnalysis.js`
- `POST /proj/subFundInveProj` | 接口名：`外部直投项目列表` | 函数：`subFundInveProj` | API文件：`src/api/ei-web/reinvestment.js:101` | 来源组件：`src/api/ei-web/reinvestment.js`、`src/api/ei-web/statisticalAnalysis.js`
- `GET /getExecleInfo` | 接口名：`子基金投项目导入` | 函数：`getExecleInfo` | API文件：`src/api/ei-web/reinvestment.js:115` | 来源组件：`src/api/ei-web/reinvestment.js`
- `POST /fund/fundLedger` | 接口名：`创新基金总投资台账` | 函数：`fundFundLedger` | API文件：`src/api/ei-web/statisticalAnalysis.js:43` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /fund/fundLedgerExport` | 接口名：`创新基金总投资台账导出` | 函数：`fundFundLedgerExport` | API文件：`src/api/ei-web/statisticalAnalysis.js:50` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `GET /fund/cloumList?groupId=${groupId}` | 接口名：`查询创新基金累计动态列` | 函数：`fundCloumList` | API文件：`src/api/ei-web/statisticalAnalysis.js:66` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /fund/fundTotalInve` | 接口名：`创新基金累计出资统计` | 函数：`fundFundTotalInve` | API文件：`src/api/ei-web/statisticalAnalysis.js:78` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `GET /fund/fundTotalInveExport` | 接口名：`创新基金累计出资统计导出` | 函数：`fundFundTotalInveExport` | API文件：`src/api/ei-web/statisticalAnalysis.js:91` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /fund/inveOutProj` | 接口名：`穿透各创新基金被投股权项目清单` | 函数：`fundInveOutProj` | API文件：`src/api/ei-web/statisticalAnalysis.js:108` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /fund/inveOutProjExport` | 接口名：`穿透各创新基金被投股权项目清单` | 函数：`fundInveOutProjExport` | API文件：`src/api/ei-web/statisticalAnalysis.js:115` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /innovation/subFundProj` | 接口名：`穿透各创新基金被投子基金项目清单` | 函数：`innovationSubFundProj` | API文件：`src/api/ei-web/statisticalAnalysis.js:131` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /innovation/subFundProjExport` | 接口名：`穿透各创新基金被投子基金项目清单` | 函数：`innovationSubFundProjExport` | API文件：`src/api/ei-web/statisticalAnalysis.js:138` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /proj/subFundInveProjExport` | 接口名：`穿透创新基金母基金被投子基金投项目清单` | 函数：`projSubFundInveProjExport` | API文件：`src/api/ei-web/statisticalAnalysis.js:161` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /innovation/landingProj` | 接口名：`已落地招商引资项目统计表` | 函数：`innovationLandingProj` | API文件：`src/api/ei-web/statisticalAnalysis.js:177` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /innovation/landingProjExport` | 接口名：`已落地招商引资项目统计表导出` | 函数：`innovationLandingProjExport` | API文件：`src/api/ei-web/statisticalAnalysis.js:185` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /innovation/confirmPromotion` | 接口名：`确认投促考核` | 函数：`innovationConfirmPromotion` | API文件：`src/api/ei-web/statisticalAnalysis.js:202` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /innovation/confirmEntered` | 接口名：`确认录入投促系统` | 函数：`innovationConfirmEntered` | API文件：`src/api/ei-web/statisticalAnalysis.js:210` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /innovation/intentionProj` | 接口名：`意向招商引资项目统计表` | 函数：`innovationIntentionProj` | API文件：`src/api/ei-web/statisticalAnalysis.js:223` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `POST /innovation/intentionProjExport` | 接口名：`意向招商引资项目统计表导出` | 函数：`innovationIntentionProjExport` | API文件：`src/api/ei-web/statisticalAnalysis.js:231` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`
- `GET /innovation/fundProjHistory` | 接口名：`创新基金重点项目推进表历史` | 函数：`fundProjHistory` | API文件：`src/api/ei-web/statisticalAnalysis.js:267` | 来源组件：`src/api/ei-web/statisticalAnalysis.js`

### 任务管理
- 组件文件：`src/api/ei-web/taskFill.js`
- `POST /taskFill/list` | 接口名：`任务填报列表` | 函数：`taskList` | API文件：`src/api/ei-web/taskFill.js:3` | 来源组件：`src/api/ei-web/taskFill.js`
- `POST /taskFill/add` | 接口名：`任务填报新增` | 函数：`taskAdd` | API文件：`src/api/ei-web/taskFill.js:10` | 来源组件：`src/api/ei-web/taskFill.js`
- `GET /taskFill/detail/${id}` | 接口名：`任务填报详情` | 函数：`taskDetail` | API文件：`src/api/ei-web/taskFill.js:17` | 来源组件：`src/api/ei-web/taskFill.js`
- `GET /taskFill/investProjList/${id}` | 接口名：`招商项目列表` | 函数：`investProjList` | API文件：`src/api/ei-web/taskFill.js:23` | 来源组件：`src/api/ei-web/taskFill.js`
- `GET /taskFill/complete` | 接口名：`任务填报完成` | 函数：`taskComplete` | API文件：`src/api/ei-web/taskFill.js:42` | 来源组件：`src/api/ei-web/taskFill.js`
- `POST taskFill/back` | 接口名：`任务填报退回` | 函数：`taskFillBack` | API文件：`src/api/ei-web/taskFill.js:56` | 来源组件：`src/api/ei-web/taskFill.js`

### 重点推进填报
- 组件文件：`src/api/ei-web/taskFill.js`
- `GET /focus/latest` | 接口名：`根据获取最新一条已填报的数据` | 函数：`focusLatest` | API文件：`src/api/ei-web/taskFill.js:36` | 来源组件：`src/api/ei-web/taskFill.js`

### 基金明细
- 组件文件：`src/api/eid-web/request.js`
- `POST /fundAccountDetail/save` | 接口名：`基金阶段` | 函数：`fundAccountDetailSave` | API文件：`src/api/eid-web/request.js:311` | 来源组件：`src/api/eid-web/request.js`
- `GET /fundAccountDetail/detainfo/${params.pkId}` | 接口名：`详情` | 函数：`fundAccountDetail` | API文件：`src/api/eid-web/request.js:320` | 来源组件：`src/api/eid-web/request.js`
- `GET /fundAccountList` | 接口名：`基金账户列表` | 函数：`fundAccountList` | API文件：`src/api/eid-web/request.js:328` | 来源组件：`src/api/eid-web/request.js`

### 合规点评
- 组件文件：`src/api/jincai/apiServer.js`
- `GET ${api.urlApi}FitList?length=${params.length}&currPage=${params.currPage}&projOrFundId=${params.projOrFundId}` | 接口名：`合规点评列表` | 函数：`getFitList` | API文件：`src/api/jincai/apiServer.js:78` | 来源组件：`src/api/jincai/apiServer.js`
- `POST ${api.urlApi}saveFitInfo` | 接口名：`保存合规点评` | 函数：`saveFitInfo` | API文件：`src/api/jincai/apiServer.js:936` | 来源组件：`src/api/jincai/apiServer.js`

### 基金幕资明细
- 组件文件：`src/api/jincai/apiServer.js`, `src/api/mujijin/fundRaise.js`
- `GET ${api.urlApi}fundShareItemList?length=${params.length}&currPage=${params.currPage}&fundId=${params.fundId}` | 接口名：`基金幕资明细列表` | 函数：`fundShareInfoListByFundId` | API文件：`src/api/jincai/apiServer.js:134` | 来源组件：`src/api/jincai/apiServer.js`
- `POST ${api.urlApi}saveFundShareItem` | 接口名：`保存基金幕资明细信息` | 函数：`saveFundShareItem` | API文件：`src/api/jincai/apiServer.js:142` | 来源组件：`src/api/jincai/apiServer.js`
- `POST ${api.urlApi}delateFundShareItem` | 接口名：`保存基金幕资明细信息` | 函数：`delateFundShareItem` | API文件：`src/api/jincai/apiServer.js:149` | 来源组件：`src/api/jincai/apiServer.js`
- `POST /shareItem/list` | 接口名：`基金幕资明细列表` | 函数：`shareItemList` | API文件：`src/api/mujijin/fundRaise.js:5` | 来源组件：`src/api/mujijin/fundRaise.js`
- `POST /shareItem/add` | 接口名：`保存基金幕资明细信息` | 函数：`shareItemSave` | API文件：`src/api/mujijin/fundRaise.js:14` | 来源组件：`src/api/mujijin/fundRaise.js`
- `DELETE /shareItem/delete` | 接口名：`删除基金幕资明细信息` | 函数：`shareItemDel` | API文件：`src/api/mujijin/fundRaise.js:23` | 来源组件：`src/api/mujijin/fundRaise.js`
- `GET /shareItem/subList` | 接口名：`基金幕资明细列表` | 函数：`subList` | API文件：`src/api/mujijin/fundRaise.js:31` | 来源组件：`src/api/mujijin/fundRaise.js`

### 企查查-同步企业
- 组件文件：`src/api/jincai/apiServer.js`, `src/api/jincai/fundPlat/apiServer.js`, `src/api/mujijin/index.js`, `src/api/qichacha/request.js`
- `GET ${api.urlApi}BPI/FUND/QCCDataGetDetailsByName?keyword=${params.keyword}` | 接口名：`南通紫琅企查查调用` | 函数：`QCCDataGetDetailsByName` | API文件：`src/api/jincai/apiServer.js:608` | 来源组件：`src/api/jincai/apiServer.js`、`src/api/qichacha/request.js`
- `POST ${api.urlApi}BPI/FUND/saveEntBaseInfo` | 接口名：`保存企业详细信息` | 函数：`saveEntBaseInfo` | API文件：`src/api/jincai/apiServer.js:616` | 来源组件：`src/api/jincai/apiServer.js`、`src/api/jincai/fundPlat/apiServer.js`、`src/api/qichacha/request.js`
- `GET /BPI/FUND/updateEnteInfo?enterpriseId=${id}` | 接口名：`企业信息一键更新` | 函数：`updateEnteInfo` | API文件：`src/api/mujijin/index.js:476` | 来源组件：`src/api/mujijin/index.js`

### 企业标签
- 组件文件：`src/api/jincai/apiServer.js`, `src/api/jincai/fundPlat/apiServer.js`
- `POST ${api.urlApi}label/saveEntItem` | 接口名：`项目管理-企业标签-详情` | 函数：`labelSaveEntItem` | API文件：`src/api/jincai/apiServer.js:1197` | 来源组件：`src/api/jincai/apiServer.js`
- `POST ${api.urlApi}label/delEntItem` | 接口名：`项目管理-企业标签-删除` | 函数：`labelDelEntItem` | API文件：`src/api/jincai/apiServer.js:1205` | 来源组件：`src/api/jincai/apiServer.js`
- `GET ${api.urlApi}label/save?labelName=${params.labelName}&labelId=${params.labelId
      }&status=${params.status}&parentId=${params.parentId ? params.parentId : ''
      }` | 接口名：`新增标签` | 函数：`labelSave` | API文件：`src/api/jincai/fundPlat/apiServer.js:1829` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `GET ${api.urlApi}label/labelItemList` | 接口名：`查询标签详情` | 函数：`labelItemList` | API文件：`src/api/jincai/fundPlat/apiServer.js:1846` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST ${api.urlApi}label/saveItem` | 接口名：`新增标签属性` | 函数：`labelSaveItem` | API文件：`src/api/jincai/fundPlat/apiServer.js:1854` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`

### 关键人士锁定
- 组件文件：`src/api/jincai/apiServer.js`
- `POST ${api.urlApi}lock/saveLockInfo` | 接口名：`保存基金幕资明细信息` | 函数：`saveLockInfo` | API文件：`src/api/jincai/apiServer.js:1221` | 来源组件：`src/api/jincai/apiServer.js`
- `GET ${api.urlApi}lock/getLockList?fundId=${params.fundId}&pageSize=${params.pageSize}&currPage=${params.currPage}` | 接口名：`关键人事锁定` | 函数：`getLockList` | API文件：`src/api/jincai/apiServer.js:1229` | 来源组件：`src/api/jincai/apiServer.js`
- `GET ${api.urlApi}lock/lockInfoDetail?fundId=${params.fundId}` | 接口名：`详情` | 函数：`lockInfoDetail` | API文件：`src/api/jincai/apiServer.js:1237` | 来源组件：`src/api/jincai/apiServer.js`

### 退出决策
- 组件文件：`src/api/jincai/fundPlat/apiServer.js`
- `GET ${api.urlApi}selectfundQuitApplyList?pageSize=${params.pageSize ? params.pageSize : 10
      }&currPage=${params.currPage ? params.currPage : 1}&projId=${params.projId
      }&status=${params.status ? params.status : ''}` | 接口名：`分页查询退出決策` | 函数：`selectfundQuitApplyList` | API文件：`src/api/jincai/fundPlat/apiServer.js:507` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST ${api.urlApi}addfundQuitApplyList` | 接口名：`新增退出決策` | 函数：`addfundQuitApplyList` | API文件：`src/api/jincai/fundPlat/apiServer.js:517` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST ${api.urlApi}updatefundQuitApplyList` | 接口名：`修改退出決策` | 函数：`updatefundQuitApplyList` | API文件：`src/api/jincai/fundPlat/apiServer.js:533` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `GET ${api.urlApi}selectfundQuitApplyDetail?appId=${params.appId}` | 接口名：`获取退出決策详情` | 函数：`selectfundQuitApplyDetail` | API文件：`src/api/jincai/fundPlat/apiServer.js:594` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`

### 重要事项接口，投后事项
- 组件文件：`src/api/jincai/fundPlat/apiServer.js`
- `GET ${api.urlApi}selectFpThreemeetingInfo?pageSize=${params.pageSize ? params.pageSize : 10
      }&currPage=${params.currPage ? params.currPage : 1}&projId=${params.projId
      }&inveId=${params.inveId}&carrier=${params.carrier}&importantType=${params.importantType
      }` | 接口名：`投基金，投项目--投后事项--分页查询` | 函数：`selectFpThreemeetingInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:602` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST ${api.urlApi}addFpThreemeetingInfo` | 接口名：`投基金，投项目--投后事项--新增` | 函数：`addFpThreemeetingInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:613` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST ${api.urlApi}updateFpThreemeetingInfo` | 接口名：`投基金，投项目--投后事项--修改` | 函数：`updateFpThreemeetingInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:621` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`
- `POST ${api.urlApi}deleteFpThreemeetingInfo?pkId=${params.pkId}` | 接口名：`投基金，投项目--投后事项--删除` | 函数：`deleteFpThreemeetingInfo` | API文件：`src/api/jincai/fundPlat/apiServer.js:629` | 来源组件：`src/api/jincai/fundPlat/apiServer.js`

### 公司看板
- 组件文件：`src/api/kanban.js`
- `POST /kanban/tuijinzhongProjList` | 接口名：`推进中项目分布` | 函数：`getTuijinzhongProjList` | API文件：`src/api/kanban.js:5` | 来源组件：`src/api/kanban.js`
- `POST /kanban/deptManageList` | 接口名：`部门运营情况` | 函数：`getDeptManageList` | API文件：`src/api/kanban.js:14` | 来源组件：`src/api/kanban.js`
- `POST /kanban/projPhaseList` | 接口名：`项目阶段分布` | 函数：`getProjPhaseList` | API文件：`src/api/kanban.js:23` | 来源组件：`src/api/kanban.js`
- `POST /kanban/projBusinessList` | 接口名：`项目行业分布` | 函数：`getProjBusinessList` | API文件：`src/api/kanban.js:32` | 来源组件：`src/api/kanban.js`
- `POST /kanban/fundOperateInfoList` | 接口名：`基金运营情况` | 函数：`getFundOperateInfoList` | API文件：`src/api/kanban.js:41` | 来源组件：`src/api/kanban.js`
- `POST /kanban/projOperateInfo` | 接口名：`项目指标接口` | 函数：`getProjOperateInfo` | API文件：`src/api/kanban.js:49` | 来源组件：`src/api/kanban.js`
- `POST /kanban/fundOperateInfo` | 接口名：`基金指标接口` | 函数：`getFundOperateInfo` | API文件：`src/api/kanban.js:58` | 来源组件：`src/api/kanban.js`
- `POST /kanban/strategy` | 接口名：`战略项目接口` | 函数：`getStrategy` | API文件：`src/api/kanban.js:74` | 来源组件：`src/api/kanban.js`
- `POST /kanban/businessIndicators` | 接口名：`经营指标接口` | 函数：`getBusinessIndicators` | API文件：`src/api/kanban.js:83` | 来源组件：`src/api/kanban.js`

### 部门看板
- 组件文件：`src/api/kanban.js`
- `POST /deptKanban/userProList` | 接口名：`人员项目分布` | 函数：`getPersonnelProjectsList` | API文件：`src/api/kanban.js:66` | 来源组件：`src/api/kanban.js`
- `POST /deptKanban/businessIndicators` | 接口名：`经营指标接口` | 函数：`getDeptBusinessIndicators` | API文件：`src/api/kanban.js:259` | 来源组件：`src/api/kanban.js`
- `POST /deptKanban/projOperateInfo` | 接口名：`在管项目指标接口` | 函数：`getDeptProjOperateInfo` | API文件：`src/api/kanban.js:267` | 来源组件：`src/api/kanban.js`
- `POST /deptKanban/projBusinessList` | 接口名：`项目行业分布` | 函数：`getDeptProjBusinessList` | API文件：`src/api/kanban.js:275` | 来源组件：`src/api/kanban.js`
- `POST /deptKanban/projPhaseList` | 接口名：`项目阶段分布` | 函数：`getDeptProjPhaseList` | API文件：`src/api/kanban.js:283` | 来源组件：`src/api/kanban.js`
- `POST /deptKanban/projStsList` | 接口名：`项目进度分布` | 函数：`getDeptProjStsList` | API文件：`src/api/kanban.js:291` | 来源组件：`src/api/kanban.js`
- `POST /deptKanban/performanceTrendList` | 接口名：`业绩完成趋势` | 函数：`getPerformanceTrendList` | API文件：`src/api/kanban.js:299` | 来源组件：`src/api/kanban.js`
- `POST /deptKanban/getAuthOrgList` | 接口名：`获取登录用户授权部门` | 函数：`getAuthOrgList` | API文件：`src/api/kanban.js:307` | 来源组件：`src/api/kanban.js`

### 运营看板
- 组件文件：`src/api/kanban.js`
- `POST /operateKanban/projOperateInfo` | 接口名：`在管项目指标接口` | 函数：`getOperateProjOperateInfo` | API文件：`src/api/kanban.js:93` | 来源组件：`src/api/kanban.js`
- `POST /operateKanban/projDeptDistribution` | 接口名：`在管项目部门分布` | 函数：`getProjDeptDistribution` | API文件：`src/api/kanban.js:117` | 来源组件：`src/api/kanban.js`
- `POST /operateKanban/projValDistribution` | 接口名：`在管项目估值分布` | 函数：`getProjValDistribution` | API文件：`src/api/kanban.js:125` | 来源组件：`src/api/kanban.js`
- `POST /operateKanban/projRegionDistribution` | 接口名：`已投项目地域分布` | 函数：`getProjRegionDistribution` | API文件：`src/api/kanban.js:133` | 来源组件：`src/api/kanban.js`
- `POST /operateKanban/projRateDistribution` | 接口名：`项目评级分布` | 函数：`getProjRateDistribution` | API文件：`src/api/kanban.js:141` | 来源组件：`src/api/kanban.js`
- `POST /operateKanban/investHisDataList` | 接口名：`历年投资分析` | 函数：`getInvestHisDataList` | API文件：`src/api/kanban.js:149` | 来源组件：`src/api/kanban.js`
- `POST /operateKanban/newProjHisDataList` | 接口名：`历年新增上市分析` | 函数：`getNewProjHisDataList` | API文件：`src/api/kanban.js:157` | 来源组件：`src/api/kanban.js`
- `POST /operateKanban/quitHisDataList` | 接口名：`历年退出分析` | 函数：`getQuitHisDataList` | API文件：`src/api/kanban.js:165` | 来源组件：`src/api/kanban.js`
- `POST /operateKanban/zgProjValueDataList` | 接口名：`在管项目市值分析` | 函数：`getZgProjValueDataList` | API文件：`src/api/kanban.js:173` | 来源组件：`src/api/kanban.js`

### 基金看板
- 组件文件：`src/api/kanban.js`, `src/api/report.js`
- `POST /fundKanban/scaleTargetData` | 接口名：`基金规模指标接口` | 函数：`getScaleTargetData` | API文件：`src/api/kanban.js:182` | 来源组件：`src/api/kanban.js`
- `POST /fundKanban/fundPhaseDistribution` | 接口名：`基金阶段分布` | 函数：`getFundPhaseDistribution` | API文件：`src/api/kanban.js:190` | 来源组件：`src/api/kanban.js`
- `POST /fundKanban/fundValue` | 接口名：`基金估值` | 函数：`getFundValue` | API文件：`src/api/kanban.js:198` | 来源组件：`src/api/kanban.js`
- `POST /fundKanban/fundEvaluateList` | 接口名：`基金评价构成` | 函数：`getFundEvaluateList` | API文件：`src/api/kanban.js:207` | 来源组件：`src/api/kanban.js`
- `POST /fundKanban/fundInveBalanceList` | 接口名：`基金剩余可投余额表` | 函数：`getFundInveBalanceList` | API文件：`src/api/kanban.js:215` | 来源组件：`src/api/kanban.js`
- `POST /fundKanban/projQuitDataList` | 接口名：`项目退出执行` | 函数：`getProjQuitDataList` | API文件：`src/api/kanban.js:230` | 来源组件：`src/api/kanban.js`
- `POST /fundKanban/fundExpireWarning` | 接口名：`基金到期预警` | 函数：`getFundExpireWarning` | API文件：`src/api/kanban.js:238` | 来源组件：`src/api/kanban.js`
- `POST /fundKanban/fundExpireWarningExport` | 接口名：`基金到期预警导出接口` | 函数：`fundExpireWarningExport` | API文件：`src/api/kanban.js:246` | 来源组件：`src/api/kanban.js`
- `POST /fundKanban/fundLastAmountList` | 接口名：`基金待分配金额` | 函数：`getFundLastAmountList` | API文件：`src/api/report.js:439` | 来源组件：`src/api/report.js`
- `POST /fundKanban/fundLastAmountListExport` | 接口名：`基金待分配金额导出` | 函数：`fundLastAmountListExport` | API文件：`src/api/report.js:448` | 来源组件：`src/api/report.js`

### 项目报
- 组件文件：`src/api/kanban.js`, `src/api/report.js`
- `POST /proj/inProgressReportForms` | 接口名：`推进中项目报表` | 函数：`inProgressReportForms` | API文件：`src/api/kanban.js:222` | 来源组件：`src/api/kanban.js`、`src/api/report.js`
- `POST /proj/inProgressReportFormsExport` | 接口名：`推进中项目报表导出` | 函数：`inProgressReportFormsExport` | API文件：`src/api/report.js:13` | 来源组件：`src/api/report.js`
- `POST /proj/inManagementReportForms` | 接口名：`在管项目报表` | 函数：`inManagementReportForms` | API文件：`src/api/report.js:57` | 来源组件：`src/api/report.js`
- `POST /proj/inManagementReportFormsExport` | 接口名：`在管项目报表导出` | 函数：`inManagementReportFormsExport` | API文件：`src/api/report.js:64` | 来源组件：`src/api/report.js`
- `POST /proj/quitReportForms` | 接口名：`退出项目报表` | 函数：`quitReportForms` | API文件：`src/api/report.js:83` | 来源组件：`src/api/report.js`
- `POST /proj/quitReportFormsExport` | 接口名：`退出项目报表导出` | 函数：`quitReportFormsExport` | API文件：`src/api/report.js:91` | 来源组件：`src/api/report.js`

### 功能权限菜单
- 组件文件：`src/api/mujijin/index.js`, `src/api/project/index.js`, `src/api/zijijin/index.js`
- `GET /menuPermissions/menuPermissionsDetailList?id=${id}` | 接口名：`获取详情页面菜单列表` | 函数：`menuPermissionsDetailList` | API文件：`src/api/mujijin/index.js:4` | 来源组件：`src/api/mujijin/index.js`、`src/api/project/index.js`、`src/api/zijijin/index.js`

### 计划管理
- 组件文件：`src/api/mujijin/index.js`
- `POST plan/list` | 接口名：`计划管理列表` | 函数：`planlist` | API文件：`src/api/mujijin/index.js:42` | 来源组件：`src/api/mujijin/index.js`

### 历史记录
- 组件文件：`src/api/mujijin/index.js`
- `POST /handleRecord/list` | 接口名：`变更记录列表` | 函数：`recordList` | API文件：`src/api/mujijin/index.js:309` | 来源组件：`src/api/mujijin/index.js`

### 基金走访/项目跟踪
- 组件文件：`src/api/mujijin/index.js`
- `POST /track/list` | 接口名：`基金走访` | 函数：`trackList` | API文件：`src/api/mujijin/index.js:324` | 来源组件：`src/api/mujijin/index.js`
- `POST /track/synergyProjList` | 接口名：`项目跟踪` | 函数：`trackProjList` | API文件：`src/api/mujijin/index.js:332` | 来源组件：`src/api/mujijin/index.js`
- `POST /track/add` | 接口名：`新增基金走访/项目跟踪、资源池走访` | 函数：`trackAdd` | API文件：`src/api/mujijin/index.js:341` | 来源组件：`src/api/mujijin/index.js`
- `POST /track/update` | 接口名：`修改基金走访/项目跟踪接口` | 函数：`trackUpdate` | API文件：`src/api/mujijin/index.js:350` | 来源组件：`src/api/mujijin/index.js`
- `GET /track/detail` | 接口名：`获取基金走访/项目跟踪接口详情` | 函数：`trackDetail` | API文件：`src/api/mujijin/index.js:359` | 来源组件：`src/api/mujijin/index.js`
- `DELETE /track/delete` | 接口名：`删除基金走访/项目跟踪接口` | 函数：`trackDel` | API文件：`src/api/mujijin/index.js:368` | 来源组件：`src/api/mujijin/index.js`

### 返投认定填报
- 组件文件：`src/api/mujijin/index.js`
- `POST /backfill/lastSuccessDetail` | 接口名：`基金最近一条审核成功的返投认定详情列表` | 函数：`lastSuccessDetail` | API文件：`src/api/mujijin/index.js:404` | 来源组件：`src/api/mujijin/index.js`
- `POST /backfill/lastSuccessOverview` | 接口名：`基金最近一条审核成功的返投认定数据预览` | 函数：`lastSuccessOverview` | API文件：`src/api/mujijin/index.js:411` | 来源组件：`src/api/mujijin/index.js`
- `POST /backfill/list` | 接口名：`返投认定填报信息列表` | 函数：`backfillList` | API文件：`src/api/mujijin/index.js:418` | 来源组件：`src/api/mujijin/index.js`
- `POST /backfill/add` | 接口名：`新增返投认定填报信息` | 函数：`backfillAdd` | API文件：`src/api/mujijin/index.js:425` | 来源组件：`src/api/mujijin/index.js`
- `DELETE /backfill/delete/${id}` | 接口名：`删除返投认定填报信息` | 函数：`backfillDel` | API文件：`src/api/mujijin/index.js:432` | 来源组件：`src/api/mujijin/index.js`
- `GET /backfill/detail/${id}` | 接口名：`获取返投认定填报信息详情` | 函数：`backfillDetail` | API文件：`src/api/mujijin/index.js:438` | 来源组件：`src/api/mujijin/index.js`

### 基金相关报表
- 组件文件：`src/api/report.js`
- `POST /fund/basicReportForms` | 接口名：`基金基本情况报表` | 函数：`basicReportForms` | API文件：`src/api/report.js:109` | 来源组件：`src/api/report.js`
- `POST /fund/basicReportFormsExport` | 接口名：`基金基本情况报表导出` | 函数：`basicReportFormsExport` | API文件：`src/api/report.js:117` | 来源组件：`src/api/report.js`
- `POST /fund/investProjReportForms` | 接口名：`基金投资项目情况报表` | 函数：`investProjReportForms` | API文件：`src/api/report.js:143` | 来源组件：`src/api/report.js`
- `POST /fund/investProjReportFormsExport` | 接口名：`基金投资项目情况报表导出` | 函数：`investProjReportFormsExport` | API文件：`src/api/report.js:159` | 来源组件：`src/api/report.js`
- `POST /fund/investorPayStatisticsReportForms` | 接口名：`基金投资人缴款统计报表` | 函数：`investorPayStatisticsReportForms` | API文件：`src/api/report.js:177` | 来源组件：`src/api/report.js`
- `POST /fund/investorPayStatisticsReportFormsExport` | 接口名：`基金投资人缴款统计报表导出` | 函数：`investorPayStatisticsReportFormsExport` | API文件：`src/api/report.js:184` | 来源组件：`src/api/report.js`
- `POST /fund/investEarningsStatisticsReportForms` | 接口名：`基金投资收益统计报表` | 函数：`investEarningsStatisticsReportForms` | API文件：`src/api/report.js:209` | 来源组件：`src/api/report.js`
- `POST /fund/investEarningsStatisticsReportFormsExport` | 接口名：`基金投资收益统计报表导出` | 函数：`investEarningsStatisticsReportFormsExport` | API文件：`src/api/report.js:216` | 来源组件：`src/api/report.js`
- `POST /fund/fundNameList` | 接口名：`基金名称下拉列表` | 函数：`getFundNameList` | API文件：`src/api/report.js:430` | 来源组件：`src/api/report.js`

### 投资人相关报表
- 组件文件：`src/api/report.js`
- `POST /investor/investFundStatisticsReportForms` | 接口名：`投资人已投基金统计报表` | 函数：`investFundStatisticsReportForms` | API文件：`src/api/report.js:234` | 来源组件：`src/api/report.js`
- `POST /fund/investFundStatisticsReportFormsExport` | 接口名：`投资人已投基金统计报表导出` | 函数：`investFundStatisticsReportFormsExport` | API文件：`src/api/report.js:241` | 来源组件：`src/api/report.js`
- `POST /investor/investProjStatisticsReportForms` | 接口名：`投资人投资项目统计报表` | 函数：`investProjStatisticsReportForms` | API文件：`src/api/report.js:259` | 来源组件：`src/api/report.js`
- `POST /investor/investProjStatisticsReportFormsExport` | 接口名：`投资人投资项目统计报表导出` | 函数：`investProjStatisticsReportFormsExport` | API文件：`src/api/report.js:266` | 来源组件：`src/api/report.js`
- `POST /custodian/fundStatisticsReportForms` | 接口名：`管理人公司管辖基金统计报表` | 函数：`fundStatisticsReportForms` | API文件：`src/api/report.js:284` | 来源组件：`src/api/report.js`
- `POST /custodian/fundStatisticsReportFormsExport` | 接口名：`管理人公司管辖基金统计报表导出` | 函数：`fundStatisticsReportFormsExport` | API文件：`src/api/report.js:300` | 来源组件：`src/api/report.js`

### 部门统计相关报表
- 组件文件：`src/api/report.js`
- `POST /department/performanceStatisticsReportForms` | 接口名：`部门投资业绩明细统计报表` | 函数：`performanceStatisticsReportForms` | API文件：`src/api/report.js:325` | 来源组件：`src/api/report.js`
- `POST /department/performanceStatisticsReportFormsExport` | 接口名：`部门投资业绩明细统计报表导出` | 函数：`performanceStatisticsReportFormsExport` | API文件：`src/api/report.js:332` | 来源组件：`src/api/report.js`
- `POST /department/investProjReportForms` | 接口名：`部门退出及浮盈明细统计报表` | 函数：`getInvestProjReportForms` | API文件：`src/api/report.js:357` | 来源组件：`src/api/report.js`
- `POST /department/investProjReportFormsExport` | 接口名：`部门退出及浮盈明细统计报表导出` | 函数：`getInvestProjReportFormsExport` | API文件：`src/api/report.js:364` | 来源组件：`src/api/report.js`

### 尽职调查报告
- 组件文件：`src/api/zijijin/index.js`
- `POST /duediligencerpt/list` | 接口名：`尽职调查报告列表` | 函数：`duediligencerptList` | API文件：`src/api/zijijin/index.js:114` | 来源组件：`src/api/zijijin/index.js`
- `POST /duediligencerpt/add` | 接口名：`新增尽职调查报告` | 函数：`duediligencerptSave` | API文件：`src/api/zijijin/index.js:355` | 来源组件：`src/api/zijijin/index.js`
- `GET /duediligencerpt/detail/${id}` | 接口名：`获取尽职调查报告详情` | 函数：`duediligencerptDetail` | API文件：`src/api/zijijin/index.js:364` | 来源组件：`src/api/zijijin/index.js`
- `DELETE /duediligencerpt/delete/${id}` | 接口名：`删除尽职调查报告` | 函数：`duediligencerptDelete` | API文件：`src/api/zijijin/index.js:372` | 来源组件：`src/api/zijijin/index.js`

### 股权变动台账
- 组件文件：`src/api/zijijin/index.js`
- `POST /changeLedger/list` | 接口名：`股权变动台账列表` | 函数：`changeLedgerlist` | API文件：`src/api/zijijin/index.js:291` | 来源组件：`src/api/zijijin/index.js`

### 项目退出申请
- 组件文件：`src/api/zijijin/index.js`
- `POST /quitApply/list` | 接口名：`项目退出申请列表` | 函数：`quitApplyList` | API文件：`src/api/zijijin/index.js:627` | 来源组件：`src/api/zijijin/index.js`
- `POST quitApply/add` | 接口名：`新增项目退出申请` | 函数：`quitApplySave` | API文件：`src/api/zijijin/index.js:636` | 来源组件：`src/api/zijijin/index.js`
- `DELETE /quitApply/delete/${id}` | 接口名：`删除项目退出申请` | 函数：`quitApplyDelete` | API文件：`src/api/zijijin/index.js:645` | 来源组件：`src/api/zijijin/index.js`
- `GET /quitApply/detail/${id}` | 接口名：`获取项目退出申请详情` | 函数：`quitApplyDetail` | API文件：`src/api/zijijin/index.js:653` | 来源组件：`src/api/zijijin/index.js`
