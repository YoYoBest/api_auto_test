# 基金管理

## 新增基金

### 【POST】-【新增基金】-【新增基金】-新增基金信息
- 路径：`/fundInfo/add`
- 描述：接口名：新增基金信息 | 函数：fundInfoSave | API文件：src/api/mujijin/index.js:71 | 来源组件：src/views/fundPlat/mujijin/component/addFund/AddDialog.vue
- 标签：新增基金 / 新增基金
- 来源：`all_api_map.md`

### 【GET】-【新增基金】-【新增基金】-根据id获取用户基本信息
- 路径：`/getLastUserInfo`
- 描述：接口名：根据id获取用户基本信息 | 函数：getPassport | API文件：src/api/user.js:10 | 来源组件：src/views/fundPlat/mujijin/component/addFund/AddDialog.vue
- 标签：新增基金 / 新增基金
- 来源：`all_api_map.md`

### 【POST】-【新增基金】-【新增基金】-基金信息列表
- 路径：`/fundInfo/list`
- 描述：接口名：基金信息列表 | 函数：fundInfoList | API文件：src/api/mujijin/index.js:12 | 来源组件：src/views/fundPlat/mujijin/component/addFund/FormPage.vue
- 标签：新增基金 / 新增基金
- 来源：`all_api_map.md`

### 【POST】-【新增基金】-【新增基金】-项目出资主体列表
- 路径：`/proj/funderList`
- 描述：接口名：项目出资主体列表 | 函数：projfunderList | API文件：src/api/mujijin/index.js:63 | 来源组件：src/views/fundPlat/mujijin/component/addFund/FormPage.vue
- 标签：新增基金 / 新增基金
- 来源：`all_api_map.md`


## 基本信息

### 【GET】-【基金详情】-【基本信息】-用户列表
- 路径：`/api/user/getUserListPage`
- 描述：接口名：用户列表 | 函数：getMangerPerson | API文件：src/api/ei-web/resourcePool.js:131 | 来源组件：src/views/fundPlat/mujijin/component/View.vue、src/views/fundPlat/mujijin/component/Modify.vue
- 标签：基金详情 / 基本信息
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基本信息】-新增基金信息
- 路径：`/fundInfo/add`
- 描述：接口名：新增基金信息 | 函数：fundInfoSave | API文件：src/api/mujijin/index.js:71 | 来源组件：src/views/fundPlat/mujijin/component/View.vue、src/views/fundPlat/mujijin/component/Modify.vue
- 标签：基金详情 / 基本信息
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基本信息】-获取基金信息详情
- 路径：`/fundInfo/detail?fundId=${id}`
- 描述：接口名：获取基金信息详情 | 函数：fundInfoDetail | API文件：src/api/mujijin/index.js:87 | 来源组件：src/views/fundPlat/mujijin/component/View.vue、src/views/fundPlat/mujijin/component/Modify.vue
- 标签：基金详情 / 基本信息
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基本信息】-基金管理人列表
- 路径：`/fundMcInfoList`
- 描述：接口名：基金管理人列表 | 函数：fundMcInfoList | API文件：src/api/ei-web/McInfo.js:20 | 来源组件：src/views/fundPlat/mujijin/component/View.vue、src/views/fundPlat/mujijin/component/Modify.vue
- 标签：基金详情 / 基本信息
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基本信息】-基金信息列表
- 路径：`/fundInfo/list`
- 描述：接口名：基金信息列表 | 函数：fundInfoList | API文件：src/api/mujijin/index.js:12 | 来源组件：src/views/fundPlat/mujijin/component/Modify.vue
- 标签：基金详情 / 基本信息
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基本信息】-项目出资主体列表
- 路径：`/proj/funderList`
- 描述：接口名：项目出资主体列表 | 函数：projfunderList | API文件：src/api/mujijin/index.js:63 | 来源组件：src/views/fundPlat/mujijin/component/Modify.vue
- 标签：基金详情 / 基本信息
- 来源：`all_api_map.md`

## 账户信息

### 【GET】-【基金详情】-【账户信息】-获取银行信息表详情
- 路径：`/bank/detail/${id}`
- 描述：接口名：获取银行信息表详情 | 函数：bankDetail | API文件：src/api/ei-web/accountInfo.js:24 | 来源组件：src/views/fundPlat/AccountInfo/components/dialog.vue
- 标签：基金详情 / 账户信息
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【账户信息】-新增银行信息表
- 路径：`/bank/add`
- 描述：接口名：新增银行信息表 | 函数：bankAdd | API文件：src/api/ei-web/accountInfo.js:31 | 来源组件：src/views/fundPlat/AccountInfo/components/dialog.vue
- 标签：基金详情 / 账户信息
- 来源：`all_api_map.md`

## 合伙人信息

### 【POST】-【基金详情】-【合伙人信息】-列表
- 路径：`/inveDetail/list`
- 描述：接口名：列表 | 函数：inveDetaillist | API文件：src/api/zijijin/index.js:242 | 来源组件：src/views/fundPlat/InvestorInformation/index.vue
- 标签：基金详情 / 合伙人信息
- 来源：`all_api_map.md`

### 【DELETE】-【基金详情】-【合伙人信息】-删除
- 路径：`/inveDetail/delete/${id}`
- 描述：接口名：删除 | 函数：inveDetaildelete | API文件：src/api/zijijin/index.js:426 | 来源组件：src/views/fundPlat/InvestorInformation/index.vue
- 标签：基金详情 / 合伙人信息
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【合伙人信息】-列表合计
- 路径：`/inveDetail/totalDetail/${fundId}`
- 描述：接口名：列表合计 | 函数：totalDetail | API文件：src/api/zijijin/index.js:775 | 来源组件：src/views/fundPlat/InvestorInformation/index.vue
- 标签：基金详情 / 合伙人信息
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【合伙人信息】-出资人信息列表
- 路径：`/inveInfo/inveInfoList`
- 描述：接口名：出资人信息列表 | 函数：inveInfoList | API文件：src/api/ei-web/inveManage.js:4 | 来源组件：src/views/fundPlat/InvestorInformation/index.vue、src/views/fundPlat/InvestorInformation/components/update.vue、src/views/fundPlat/InvestorInformation/components/updatedetail.vue
- 标签：基金详情 / 合伙人信息
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【合伙人信息】-新增
- 路径：`/inveDetail/add`
- 描述：接口名：新增 | 函数：inveDetailadd | API文件：src/api/ei-web/projPart.js:1260 | 来源组件：src/views/fundPlat/InvestorInformation/index.vue、src/views/fundPlat/InvestorInformation/components/update.vue、src/views/fundPlat/InvestorInformation/components/updatedetail.vue
- 标签：基金详情 / 合伙人信息
- 来源：`all_api_map.md`

## 基金走访

### 【POST】-【基金详情】-【基金走访】-基金走访
- 路径：`/track/list`
- 描述：接口名：基金走访 | 函数：trackList | API文件：src/api/mujijin/index.js:324 | 来源组件：src/views/fundPlat/fundVisit/index.vue
- 标签：基金详情 / 基金走访
- 来源：`all_api_map.md`

### 【DELETE】-【基金详情】-【基金走访】-删除基金走访/项目跟踪接口
- 路径：`/track/delete`
- 描述：接口名：删除基金走访/项目跟踪接口 | 函数：trackDel | API文件：src/api/mujijin/index.js:368 | 来源组件：src/views/fundPlat/fundVisit/index.vue
- 标签：基金详情 / 基金走访
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金走访】-根据id获取用户基本信息
- 路径：`/getLastUserInfo`
- 描述：接口名：根据id获取用户基本信息 | 函数：getPassport | API文件：src/api/user.js:10 | 来源组件：src/views/fundPlat/fundVisit/components/update.vue
- 标签：基金详情 / 基金走访
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金走访】-新增基金走访/项目跟踪、资源池走访
- 路径：`/track/add`
- 描述：接口名：新增基金走访/项目跟踪、资源池走访 | 函数：trackAdd | API文件：src/api/mujijin/index.js:341 | 来源组件：src/views/fundPlat/fundVisit/components/update.vue
- 标签：基金详情 / 基金走访
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金走访】-修改基金走访/项目跟踪接口
- 路径：`/track/update`
- 描述：接口名：修改基金走访/项目跟踪接口 | 函数：trackUpdate | API文件：src/api/mujijin/index.js:350 | 来源组件：src/views/fundPlat/fundVisit/components/update.vue
- 标签：基金详情 / 基金走访
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金走访】-获取基金走访/项目跟踪接口详情
- 路径：`/track/detail`
- 描述：接口名：获取基金走访/项目跟踪接口详情 | 函数：trackDetail | API文件：src/api/mujijin/index.js:359 | 来源组件：src/views/fundPlat/fundVisit/components/update.vue
- 标签：基金详情 / 基金走访
- 来源：`all_api_map.md`

## 基金立项

### 【POST】-【基金详情】-【基金立项】-基金立项列表
- 路径：`/meetingDetail/fundAppList`
- 描述：接口名：基金立项列表 | 函数：meetingDetailfundAppList | API文件：src/api/zijijin/index.js:150 | 来源组件：src/views/fundPlat/fundestablishment/index.vue
- 标签：基金详情 / 基金立项
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金立项】-基金议案详情
- 路径：`/meetingDetail/fundMeetingDelete?detailId=${id}`
- 描述：接口名：基金议案详情 | 函数：meetingDetailfundMeetingDelete | API文件：src/api/zijijin/index.js:384 | 来源组件：src/views/fundPlat/fundestablishment/index.vue
- 标签：基金详情 / 基金立项
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金立项】-基金立项详情/预审会、投决会
- 路径：`/meetingDetail/fundMeetingDetail?detailId=${detailId}&inveId=${inveId`
- 描述：基金立项
- 标签：基金详情 / 基金立项
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金立项】-获取会议管理-会议结果-会议结果录入详情
- 路径：`/result/detailInfo`
- 描述：接口名：获取会议管理-会议结果-会议结果录入详情 | 函数：resultDetail | API文件：src/api/ei-web/projPart.js:244 | 来源组件：src/views/fundPlat/fundestablishment/index.vue
- 标签：基金详情 / 基金立项
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金立项】-根据id获取用户基本信息
- 路径：`/getLastUserInfo`
- 描述：接口名：根据id获取用户基本信息 | 函数：getPassport | API文件：src/api/user.js:10 | 来源组件：src/views/fundPlat/fundestablishment/components/update.vue、src/views/fundPlat/fundestablishment/components/updatedetail.vue
- 标签：基金详情 / 基金立项
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金立项】-新增基金立项
- 路径：`/meetingDetail/addFundApp`
- 描述：接口名：新增基金立项 | 函数：meetingDetailaddFundApp | API文件：src/api/ei-web/projPart.js:1188 | 来源组件：src/views/fundPlat/fundestablishment/components/update.vue、src/views/fundPlat/fundestablishment/components/updatedetail.vue
- 标签：基金详情 / 基金立项
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金立项】-会议案名称获取接口
- 路径：`/meetingDetail/generateName?businessId=${projId}&meetingType=${meetingType}`
- 描述：接口名：会议案名称获取接口 | 函数：meetingDetailgenerateName | API文件：src/api/ei-web/projPart.js:58 | 来源组件：src/views/fundPlat/fundestablishment/components/updatedetail.vue
- 标签：基金详情 / 基金立项
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金立项】-基本信息保存接口
- 路径：`/backUp/saveBaseInfo`
- 描述：接口名：基本信息保存接口 | 函数：backUpsaveBaseInfo | API文件：src/api/ei-web/projPart.js:78 | 来源组件：src/views/fundPlat/fundestablishment/components/updatedetail.vue
- 标签：基金详情 / 基金立项
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金立项】-返回基本信息
- 路径：`/backUp/getBaseInfo?businessId=${businessId}&businessType=${businessType}`
- 描述：接口名：返回基本信息 | 函数：backUpgetBaseInfo | API文件：src/api/ei-web/projPart.js:93 | 来源组件：src/views/fundPlat/fundestablishment/components/updatedetail.vue
- 标签：基金详情 / 基金立项
- 来源：`all_api_map.md`

## 基金尽调

### 【POST】-【基金详情】-【基金尽调】-项目尽调列表
- 路径：`/surveyPlan/list`
- 描述：接口名：项目尽调列表 | 函数：list | API文件：src/api/ei-web/surveyPlan.js:3 | 来源组件：src/views/fundPlat/fundInvestigate/index.vue
- 标签：基金详情 / 基金尽调
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金尽调】-项目尽调新增
- 路径：`/surveyPlan/add`
- 描述：接口名：项目尽调新增 | 函数：add | API文件：src/api/ei-web/surveyPlan.js:18 | 来源组件：src/views/fundPlat/fundInvestigate/index.vue
- 标签：基金详情 / 基金尽调
- 来源：`all_api_map.md`

### 【DELETE】-【基金详情】-【基金尽调】-项目尽调删除
- 路径：`/surveyPlan/delete/${id}`
- 描述：接口名：项目尽调删除 | 函数：del | API文件：src/api/ei-web/surveyPlan.js:26 | 来源组件：src/views/fundPlat/fundInvestigate/index.vue
- 标签：基金详情 / 基金尽调
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金尽调】-获取项目尽调详情
- 路径：`/surveyPlan/detail/${id}`
- 描述：接口名：获取项目尽调详情 | 函数：detail | API文件：src/api/ei-web/surveyPlan.js:11 | 来源组件：src/views/fundPlat/fundInvestigate/form.vue
- 标签：基金详情 / 基金尽调
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金尽调】-用户列表
- 路径：`/api/user/getUserListPage`
- 描述：接口名：用户列表 | 函数：getMangerPerson | API文件：src/api/ei-web/resourcePool.js:131 | 来源组件：src/views/fundPlat/fundInvestigate/form.vue
- 标签：基金详情 / 基金尽调
- 来源：`all_api_map.md`

## 预审会

### 【POST】-【基金详情】-【预审会】-基金议案列表
- 路径：`/meetingDetail/fundMeetingList`
- 描述：接口名：基金议案列表 | 函数：meetingDetailfundMeetingList | API文件：src/api/zijijin/index.js:128 | 来源组件：src/views/fundPlat/fundInveMeeting/index.vue
- 标签：基金详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【预审会】-基金议案详情
- 路径：`/meetingDetail/fundMeetingDelete?detailId=${id}`
- 描述：接口名：基金议案详情 | 函数：meetingDetailfundMeetingDelete | API文件：src/api/zijijin/index.js:384 | 来源组件：src/views/fundPlat/fundInveMeeting/index.vue
- 标签：基金详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【预审会】-返回基本信息
- 路径：`/backUp/getBaseInfo?businessId=${businessId}&businessType=${businessType}`
- 描述：接口名：返回基本信息 | 函数：backUpgetBaseInfo | API文件：src/api/ei-web/projPart.js:93 | 来源组件：src/views/fundPlat/fundInveMeeting/index.vue、src/views/fundPlat/fundInveMeeting/components/update.vue、src/views/fundPlat/fundInveMeeting/components/updatedetail.vue、src/views/fundPlat/fundInveMeeting/components/feedback.vue
- 标签：基金详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【预审会】-基金立项详情/预审会、投决会
- 路径：`/meetingDetail/fundMeetingDetail?detailId=${detailId}&inveId=${inveId`
- 描述：预审会
- 标签：基金详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【预审会】-获取会议管理-会议结果-会议结果录入详情
- 路径：`/result/detailInfo`
- 描述：接口名：获取会议管理-会议结果-会议结果录入详情 | 函数：resultDetail | API文件：src/api/ei-web/projPart.js:244 | 来源组件：src/views/fundPlat/fundInveMeeting/index.vue
- 标签：基金详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【预审会】-根据id获取用户基本信息
- 路径：`/getLastUserInfo`
- 描述：接口名：根据id获取用户基本信息 | 函数：getPassport | API文件：src/api/user.js:10 | 来源组件：src/views/fundPlat/fundInveMeeting/components/update.vue、src/views/fundPlat/fundInveMeeting/components/updatedetail.vue
- 标签：基金详情 / 预审会
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【预审会】-列表
- 路径：`/inveDetail/list`
- 描述：接口名：列表 | 函数：inveDetaillist | API文件：src/api/zijijin/index.js:242 | 来源组件：src/views/fundPlat/fundInveMeeting/components/update.vue、src/views/fundPlat/fundInveMeeting/components/updatedetail.vue
- 标签：基金详情 / 预审会
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【预审会】-基本信息保存接口
- 路径：`/backUp/saveBaseInfo`
- 描述：接口名：基本信息保存接口 | 函数：backUpsaveBaseInfo | API文件：src/api/ei-web/projPart.js:78 | 来源组件：src/views/fundPlat/fundInveMeeting/components/update.vue
- 标签：基金详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【预审会】-基金预审会的最新审核的数据
- 路径：`/meetingDetail/initMeetingDetail`
- 描述：接口名：基金预审会的最新审核的数据 | 函数：initMeetingDetail | API文件：src/api/ei-web/projPart.js:117 | 来源组件：src/views/fundPlat/fundInveMeeting/components/update.vue
- 标签：基金详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【预审会】-获取当前登录人的部门总监
- 路径：`/meetingDetail/getDeptManager`
- 描述：接口名：获取当前登录人的部门总监 | 函数：meetingDetailgetDeptManager | API文件：src/api/ei-web/projPart.js:1146 | 来源组件：src/views/fundPlat/fundInveMeeting/components/update.vue
- 标签：基金详情 / 预审会
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【预审会】-基金保存预审会
- 路径：`/meetingDetail/addFundMeeting`
- 描述：接口名：基金保存预审会 | 函数：meetingDetailaddFundMeeting | API文件：src/api/ei-web/projPart.js:1153 | 来源组件：src/views/fundPlat/fundInveMeeting/components/update.vue
- 标签：基金详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【预审会】-获取基金信息详情
- 路径：`/fundInfo/detail?fundId=${id}`
- 描述：接口名：获取基金信息详情 | 函数：fundInfoDetail | API文件：src/api/mujijin/index.js:87 | 来源组件：src/views/fundPlat/fundInveMeeting/components/updatedetail.vue
- 标签：基金详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【预审会】-会议案名称获取接口
- 路径：`/meetingDetail/generateName?businessId=${projId}&meetingType=${meetingType}`
- 描述：接口名：会议案名称获取接口 | 函数：meetingDetailgenerateName | API文件：src/api/ei-web/projPart.js:58 | 来源组件：src/views/fundPlat/fundInveMeeting/components/updatedetail.vue
- 标签：基金详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【预审会】-会议管理获取详情
- 路径：`/investMeeting/detail/?detailId=${detailId}&meetingId=${meetingId}`
- 描述：接口名：会议管理获取详情 | 函数：investMeetingdetail | API文件：src/api/ei-web/projPart.js:192 | 来源组件：src/views/fundPlat/fundInveMeeting/components/updatedetail.vue、src/views/fundPlat/fundInveMeeting/components/feedback.vue
- 标签：基金详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【预审会】-获取议案价值与风险判断表详情
- 路径：`/meetingDetail/riskDeatil?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}&inveId=${inveId}`
- 描述：接口名：获取议案价值与风险判断表详情 | 函数：meetingDetailriskDeatil | API文件：src/api/ei-web/projPart.js:157 | 来源组件：src/views/fundPlat/fundInveMeeting/components/feedback.vue
- 标签：基金详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【预审会】-获取财务信息
- 路径：`/meetingDetail/financeDeatil?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}&inveId=${inveId}`
- 描述：接口名：获取财务信息 | 函数：meetingDetailfinanceDeatil | API文件：src/api/ei-web/projPart.js:169 | 来源组件：src/views/fundPlat/fundInveMeeting/components/feedback.vue
- 标签：基金详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【预审会】-获取拟定主要条款信息
- 路径：`/meetingDetail/termsDeatil?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}&inveId=${inveId}`
- 描述：接口名：获取拟定主要条款信息 | 函数：meetingDetailtermsDeatil | API文件：src/api/ei-web/projPart.js:175 | 来源组件：src/views/fundPlat/fundInveMeeting/components/feedback.vue
- 标签：基金详情 / 预审会
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【预审会】-基金投资决策结果反馈
- 路径：`/meetingDetail/resultFeedBack`
- 描述：接口名：基金投资决策结果反馈 | 函数：meetingDetailresultFeedBack | API文件：src/api/ei-web/projPart.js:237 | 来源组件：src/views/fundPlat/fundInveMeeting/components/feedback.vue
- 标签：基金详情 / 预审会
- 来源：`all_api_map.md`

## 支委会

### 【GET】-【基金详情】-【支委会】-会议公共接分页
- 路径：`/meetingDetail/allMeetingList`
- 描述：接口名：会议公共接分页 | 函数：allMeetingList | API文件：src/api/mujijin/index.js:445 | 来源组件：src/views/fundPlat/meetingCollection/index.vue、src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 支委会
- 来源：`all_api_map.md`

### 【DELETE】-【基金详情】-【支委会】-删除会议
- 路径：`/meetingDetail/deleteAllMeeting`
- 描述：接口名：删除会议 | 函数：deleteAllMeeting | API文件：src/api/mujijin/index.js:461 | 来源组件：src/views/fundPlat/meetingCollection/index.vue
- 标签：基金详情 / 支委会
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【支委会】-会议公共接口线新增
- 路径：`/meetingDetail/addAllMeeting`
- 描述：接口名：会议公共接口线新增 | 函数：addAllMeeting | API文件：src/api/mujijin/index.js:453 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 支委会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【支委会】-会议公共接口
- 路径：`/investMeeting/meetingDetail`
- 描述：接口名：会议公共接口 | 函数：meetingDetail | API文件：src/api/mujijin/index.js:468 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 支委会
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【支委会】-基金议案列表
- 路径：`/meetingDetail/fundMeetingList`
- 描述：接口名：基金议案列表 | 函数：meetingDetailfundMeetingList | API文件：src/api/zijijin/index.js:128 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 支委会
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【支委会】-项目预审会投决会列表
- 路径：`/meetingDetail/projMeetingList`
- 描述：接口名：项目预审会投决会列表 | 函数：meetingDetailProjList | API文件：src/api/zijijin/index.js:136 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 支委会
- 来源：`all_api_map.md`

## 投审会

### 【POST】-【基金详情】-【投审会】-基金议案列表
- 路径：`/meetingDetail/fundMeetingList`
- 描述：接口名：基金议案列表 | 函数：meetingDetailfundMeetingList | API文件：src/api/zijijin/index.js:128 | 来源组件：src/views/fundPlat/fundInveVoteCommittee/index.vue
- 标签：基金详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投审会】-基金议案详情
- 路径：`/meetingDetail/fundMeetingDelete?detailId=${id}`
- 描述：接口名：基金议案详情 | 函数：meetingDetailfundMeetingDelete | API文件：src/api/zijijin/index.js:384 | 来源组件：src/views/fundPlat/fundInveVoteCommittee/index.vue
- 标签：基金详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投审会】-返回基本信息
- 路径：`/backUp/getBaseInfo?businessId=${businessId}&businessType=${businessType}`
- 描述：接口名：返回基本信息 | 函数：backUpgetBaseInfo | API文件：src/api/ei-web/projPart.js:93 | 来源组件：src/views/fundPlat/fundInveVoteCommittee/index.vue、src/views/fundPlat/fundInveVoteCommittee/components/update.vue、src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue
- 标签：基金详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投审会】-基金立项详情/预审会、投决会
- 路径：`/meetingDetail/fundMeetingDetail?detailId=${detailId}&inveId=${inveId`
- 描述：投审会
- 标签：基金详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投审会】-会议管理获取详情
- 路径：`/investMeeting/detail/?detailId=${detailId}&meetingId=${meetingId}`
- 描述：接口名：会议管理获取详情 | 函数：investMeetingdetail | API文件：src/api/ei-web/projPart.js:192 | 来源组件：src/views/fundPlat/fundInveVoteCommittee/index.vue、src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue
- 标签：基金详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投审会】-根据id获取用户基本信息
- 路径：`/getLastUserInfo`
- 描述：接口名：根据id获取用户基本信息 | 函数：getPassport | API文件：src/api/user.js:10 | 来源组件：src/views/fundPlat/fundInveVoteCommittee/components/update.vue、src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue
- 标签：基金详情 / 投审会
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【投审会】-列表
- 路径：`/inveDetail/list`
- 描述：接口名：列表 | 函数：inveDetaillist | API文件：src/api/zijijin/index.js:242 | 来源组件：src/views/fundPlat/fundInveVoteCommittee/components/update.vue、src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue
- 标签：基金详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投审会】-基金预审会的最新审核的数据
- 路径：`/meetingDetail/initMeetingDetail`
- 描述：接口名：基金预审会的最新审核的数据 | 函数：initMeetingDetail | API文件：src/api/ei-web/projPart.js:117 | 来源组件：src/views/fundPlat/fundInveVoteCommittee/components/update.vue
- 标签：基金详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投审会】-获取当前登录人的部门总监
- 路径：`/meetingDetail/getDeptManager`
- 描述：接口名：获取当前登录人的部门总监 | 函数：meetingDetailgetDeptManager | API文件：src/api/ei-web/projPart.js:1146 | 来源组件：src/views/fundPlat/fundInveVoteCommittee/components/update.vue
- 标签：基金详情 / 投审会
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【投审会】-基金保存投决会
- 路径：`/meetingDetail/addFundDecisionMeeting`
- 描述：接口名：基金保存投决会 | 函数：addFundDecisionMeeting | API文件：src/api/ei-web/projPart.js:1174 | 来源组件：src/views/fundPlat/fundInveVoteCommittee/components/update.vue
- 标签：基金详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投审会】-获取基金信息详情
- 路径：`/fundInfo/detail?fundId=${id}`
- 描述：接口名：获取基金信息详情 | 函数：fundInfoDetail | API文件：src/api/mujijin/index.js:87 | 来源组件：src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue
- 标签：基金详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投审会】-会议案名称获取接口
- 路径：`/meetingDetail/generateName?businessId=${projId}&meetingType=${meetingType}`
- 描述：接口名：会议案名称获取接口 | 函数：meetingDetailgenerateName | API文件：src/api/ei-web/projPart.js:58 | 来源组件：src/views/fundPlat/fundInveVoteCommittee/components/updatedetail.vue
- 标签：基金详情 / 投审会
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【投审会】-基金投资决策结果反馈
- 路径：`/meetingDetail/resultFeedBack`
- 描述：接口名：基金投资决策结果反馈 | 函数：meetingDetailresultFeedBack | API文件：src/api/ei-web/projPart.js:237 | 来源组件：src/views/fundPlat/fundInveVoteCommittee/components/feedback.vue
- 标签：基金详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投审会】-获取会议管理-会议结果-会议结果录入详情
- 路径：`/result/detailInfo`
- 描述：接口名：获取会议管理-会议结果-会议结果录入详情 | 函数：resultDetail | API文件：src/api/ei-web/projPart.js:244 | 来源组件：src/views/fundPlat/fundInveVoteCommittee/components/feedback.vue
- 标签：基金详情 / 投审会
- 来源：`all_api_map.md`

## 党组织

### 【GET】-【基金详情】-【党组织】-会议公共接分页
- 路径：`/meetingDetail/allMeetingList`
- 描述：接口名：会议公共接分页 | 函数：allMeetingList | API文件：src/api/mujijin/index.js:445 | 来源组件：src/views/fundPlat/meetingCollection/index.vue、src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 党组织
- 来源：`all_api_map.md`

### 【DELETE】-【基金详情】-【党组织】-删除会议
- 路径：`/meetingDetail/deleteAllMeeting`
- 描述：接口名：删除会议 | 函数：deleteAllMeeting | API文件：src/api/mujijin/index.js:461 | 来源组件：src/views/fundPlat/meetingCollection/index.vue
- 标签：基金详情 / 党组织
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【党组织】-会议公共接口线新增
- 路径：`/meetingDetail/addAllMeeting`
- 描述：接口名：会议公共接口线新增 | 函数：addAllMeeting | API文件：src/api/mujijin/index.js:453 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 党组织
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【党组织】-会议公共接口
- 路径：`/investMeeting/meetingDetail`
- 描述：接口名：会议公共接口 | 函数：meetingDetail | API文件：src/api/mujijin/index.js:468 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 党组织
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【党组织】-基金议案列表
- 路径：`/meetingDetail/fundMeetingList`
- 描述：接口名：基金议案列表 | 函数：meetingDetailfundMeetingList | API文件：src/api/zijijin/index.js:128 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 党组织
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【党组织】-项目预审会投决会列表
- 路径：`/meetingDetail/projMeetingList`
- 描述：接口名：项目预审会投决会列表 | 函数：meetingDetailProjList | API文件：src/api/zijijin/index.js:136 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 党组织
- 来源：`all_api_map.md`

## 董事会/总经办会

### 【GET】-【基金详情】-【董事会/总经办会】-会议公共接分页
- 路径：`/meetingDetail/allMeetingList`
- 描述：接口名：会议公共接分页 | 函数：allMeetingList | API文件：src/api/mujijin/index.js:445 | 来源组件：src/views/fundPlat/meetingCollection/index.vue、src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 董事会/总经办会
- 来源：`all_api_map.md`

### 【DELETE】-【基金详情】-【董事会/总经办会】-删除会议
- 路径：`/meetingDetail/deleteAllMeeting`
- 描述：接口名：删除会议 | 函数：deleteAllMeeting | API文件：src/api/mujijin/index.js:461 | 来源组件：src/views/fundPlat/meetingCollection/index.vue
- 标签：基金详情 / 董事会/总经办会
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【董事会/总经办会】-会议公共接口线新增
- 路径：`/meetingDetail/addAllMeeting`
- 描述：接口名：会议公共接口线新增 | 函数：addAllMeeting | API文件：src/api/mujijin/index.js:453 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 董事会/总经办会
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【董事会/总经办会】-会议公共接口
- 路径：`/investMeeting/meetingDetail`
- 描述：接口名：会议公共接口 | 函数：meetingDetail | API文件：src/api/mujijin/index.js:468 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 董事会/总经办会
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【董事会/总经办会】-基金议案列表
- 路径：`/meetingDetail/fundMeetingList`
- 描述：接口名：基金议案列表 | 函数：meetingDetailfundMeetingList | API文件：src/api/zijijin/index.js:128 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 董事会/总经办会
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【董事会/总经办会】-项目预审会投决会列表
- 路径：`/meetingDetail/projMeetingList`
- 描述：接口名：项目预审会投决会列表 | 函数：meetingDetailProjList | API文件：src/api/zijijin/index.js:136 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 董事会/总经办会
- 来源：`all_api_map.md`

## 市政府决策研究

### 【GET】-【基金详情】-【市政府决策研究】-会议公共接分页
- 路径：`/meetingDetail/allMeetingList`
- 描述：接口名：会议公共接分页 | 函数：allMeetingList | API文件：src/api/mujijin/index.js:445 | 来源组件：src/views/fundPlat/meetingCollection/index.vue、src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 市政府决策研究
- 来源：`all_api_map.md`

### 【DELETE】-【基金详情】-【市政府决策研究】-删除会议
- 路径：`/meetingDetail/deleteAllMeeting`
- 描述：接口名：删除会议 | 函数：deleteAllMeeting | API文件：src/api/mujijin/index.js:461 | 来源组件：src/views/fundPlat/meetingCollection/index.vue
- 标签：基金详情 / 市政府决策研究
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【市政府决策研究】-会议公共接口线新增
- 路径：`/meetingDetail/addAllMeeting`
- 描述：接口名：会议公共接口线新增 | 函数：addAllMeeting | API文件：src/api/mujijin/index.js:453 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 市政府决策研究
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【市政府决策研究】-会议公共接口
- 路径：`/investMeeting/meetingDetail`
- 描述：接口名：会议公共接口 | 函数：meetingDetail | API文件：src/api/mujijin/index.js:468 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 市政府决策研究
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【市政府决策研究】-基金议案列表
- 路径：`/meetingDetail/fundMeetingList`
- 描述：接口名：基金议案列表 | 函数：meetingDetailfundMeetingList | API文件：src/api/zijijin/index.js:128 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 市政府决策研究
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【市政府决策研究】-项目预审会投决会列表
- 路径：`/meetingDetail/projMeetingList`
- 描述：接口名：项目预审会投决会列表 | 函数：meetingDetailProjList | API文件：src/api/zijijin/index.js:136 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：基金详情 / 市政府决策研究
- 来源：`all_api_map.md`

## 市国资委备案

### 【POST】-【基金详情】-【市国资委备案】-列表市国资委备案
- 路径：`/assetsRecord/list`
- 描述：接口名：列表市国资委备案 | 函数：assetsRecordList | API文件：src/api/ei-web/businessView.js:736 | 来源组件：src/views/fundPlat/fundAssetsRecord/index.vue
- 标签：基金详情 / 市国资委备案
- 来源：`all_api_map.md`

### 【DELETE】-【基金详情】-【市国资委备案】-删除
- 路径：`/assetsRecord/delete/${id}`
- 描述：接口名：删除 | 函数：assetsRecordDelete | API文件：src/api/ei-web/businessView.js:759 | 来源组件：src/views/fundPlat/fundAssetsRecord/index.vue
- 标签：基金详情 / 市国资委备案
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【市国资委备案】-获取详情
- 路径：`/assetsRecord/detail/${id}`
- 描述：接口名：获取详情 | 函数：assetsRecordDetail | API文件：src/api/ei-web/businessView.js:744 | 来源组件：src/views/fundPlat/fundAssetsRecord/components/form.vue
- 标签：基金详情 / 市国资委备案
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【市国资委备案】-保存
- 路径：`/assetsRecord/save`
- 描述：接口名：保存 | 函数：assetsRecordSave | API文件：src/api/ei-web/businessView.js:751 | 来源组件：src/views/fundPlat/fundAssetsRecord/components/form.vue
- 标签：基金详情 / 市国资委备案
- 来源：`all_api_map.md`

## 协议签订

### 【GET】-【基金详情】-【协议签订】-投资协议数据表列表
- 路径：`/contractFile/listAggree`
- 描述：接口名：投资协议数据表列表 | 函数：contractFilelistAggree | API文件：src/api/ei-web/projPart.js:823 | 来源组件：src/views/fundPlat/mujijin/investmentAgreement/index.vue、src/views/fundPlat/mujijin/investmentAgreement/components/restockModal.vue
- 标签：基金详情 / 协议签订
- 来源：`all_api_map.md`

### 【DELETE】-【基金详情】-【协议签订】-删除投资协议数据表
- 路径：`/contractFile/deleteAggree/${id}`
- 描述：接口名：删除投资协议数据表 | 函数：contractFiledeleteAggree | API文件：src/api/ei-web/projPart.js:845 | 来源组件：src/views/fundPlat/mujijin/investmentAgreement/index.vue
- 标签：基金详情 / 协议签订
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【协议签订】-获取项目合同文件信息详情
- 路径：`/contractFile/detail/${id}`
- 描述：接口名：获取项目合同文件信息详情 | 函数：contractFiledetail | API文件：src/api/ei-web/projPart.js:858 | 来源组件：src/views/fundPlat/mujijin/investmentAgreement/index.vue、src/views/fundPlat/mujijin/investmentAgreement/components/update.vue
- 标签：基金详情 / 协议签订
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【协议签订】-项目出资主体列表
- 路径：`/proj/funderList`
- 描述：接口名：项目出资主体列表 | 函数：getfundInfo | API文件：src/api/ei-web/resourcePool.js:43 | 来源组件：src/views/fundPlat/mujijin/investmentAgreement/index.vue
- 标签：基金详情 / 协议签订
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【协议签订】-用户列表
- 路径：`/api/user/getUserListPage`
- 描述：接口名：用户列表 | 函数：getMangerPerson | API文件：src/api/ei-web/resourcePool.js:131 | 来源组件：src/views/fundPlat/mujijin/investmentAgreement/index.vue
- 标签：基金详情 / 协议签订
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【协议签订】-根据id获取用户基本信息
- 路径：`/getLastUserInfo`
- 描述：接口名：根据id获取用户基本信息 | 函数：getPassport | API文件：src/api/user.js:10 | 来源组件：src/views/fundPlat/mujijin/investmentAgreement/components/update.vue、src/views/fundPlat/mujijin/investmentAgreement/components/updateCopy.vue
- 标签：基金详情 / 协议签订
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【协议签订】-获取协议编码
- 路径：`/contractFile/getCode`
- 描述：接口名：获取协议编码 | 函数：contractFilegetCode | API文件：src/api/ei-web/projPart.js:888 | 来源组件：src/views/fundPlat/mujijin/investmentAgreement/components/update.vue
- 标签：基金详情 / 协议签订
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【协议签订】-基金新增投资协议
- 路径：`/contractFile/addFundAggree`
- 描述：接口名：基金新增投资协议 | 函数：addFundAggree | API文件：src/api/ei-web/projPart.js:903 | 来源组件：src/views/fundPlat/mujijin/investmentAgreement/components/update.vue
- 标签：基金详情 / 协议签订
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【协议签订】-新增投资协议
- 路径：`/contractFile/addAggree`
- 描述：接口名：新增投资协议 | 函数：addAggree | API文件：src/api/ei-web/projPart.js:896 | 来源组件：src/views/fundPlat/mujijin/investmentAgreement/components/updateCopy.vue
- 标签：基金详情 / 协议签订
- 来源：`all_api_map.md`

## 基金出资

### 【POST】-【基金详情】-【基金出资】-基金投资支付列表
- 路径：`/payment/listFund`
- 描述：接口名：基金投资支付列表 | 函数：paymentlistFund | API文件：src/api/zijijin/index.js:183 | 来源组件：src/views/fundPlat/Contributions/index.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【DELETE】-【基金详情】-【基金出资】-删除投资支付表（四合一）
- 路径：`/payment/delete/${id}`
- 描述：接口名：删除投资支付表（四合一） | 函数：paymentdelete | API文件：src/api/zijijin/index.js:390 | 来源组件：src/views/fundPlat/Contributions/index.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金出资】-基金/项目投资支付详情
- 路径：`/payment/detailFund/${id}`
- 描述：接口名：基金/项目投资支付详情 | 函数：paymentdetailFund | API文件：src/api/ei-web/projPart.js:99 | 来源组件：src/views/fundPlat/Contributions/index.vue、src/views/fundPlat/Contributions/components/update.vue、src/views/fundPlat/Contributions/components/updatedetail.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金出资】-新增基金详情-出资初始化数据
- 路径：`/payment/contractInitDetail`
- 描述：接口名：新增基金详情-出资初始化数据 | 函数：contractInitDetail | API文件：src/api/ei-web/projPart.js:1209 | 来源组件：src/views/fundPlat/Contributions/index.vue、src/views/fundPlat/Contributions/components/update.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金出资】-会议公共接分页
- 路径：`/meetingDetail/allMeetingList`
- 描述：接口名：会议公共接分页 | 函数：allMeetingList | API文件：src/api/mujijin/index.js:445 | 来源组件：src/views/fundPlat/Contributions/index.vue、src/views/fundPlat/Contributions/components/update.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金出资】-列表
- 路径：`/inveDetail/list`
- 描述：接口名：列表 | 函数：inveDetaillist | API文件：src/api/zijijin/index.js:242 | 来源组件：src/views/fundPlat/Contributions/components/update.vue、src/views/fundPlat/Contributions/components/updatedetail.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金出资】-根据id获取用户基本信息
- 路径：`/getLastUserInfo`
- 描述：接口名：根据id获取用户基本信息 | 函数：getPassport | API文件：src/api/user.js:10 | 来源组件：src/views/fundPlat/Contributions/components/update.vue、src/views/fundPlat/Contributions/components/updatedetail.vue、src/views/fundPlat/mujijin/investmentAgreement/components/update.vue、src/views/fundPlat/mujijin/investmentAgreement/components/updateCopy.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金出资】-投资支付新增
- 路径：`/payment/addFund`
- 描述：接口名：投资支付新增 | 函数：paymentaddFund | API文件：src/api/ei-web/projPart.js:1195 | 来源组件：src/views/fundPlat/Contributions/components/update.vue、src/views/fundPlat/Contributions/components/updatedetail.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金出资】-用户列表
- 路径：`/api/user/getUserListPage`
- 描述：接口名：用户列表 | 函数：getMangerPerson | API文件：src/api/ei-web/resourcePool.js:131 | 来源组件：src/views/fundPlat/Contributions/components/update.vue、src/views/fundPlat/Contributions/components/updatedetail.vue、src/views/fundPlat/reinvestProj/update.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金出资】-基金管理人列表
- 路径：`/fundMcInfoList`
- 描述：接口名：基金管理人列表 | 函数：fundMcInfoList | API文件：src/api/ei-web/McInfo.js:20 | 来源组件：src/views/fundPlat/Contributions/components/update.vue、src/views/fundPlat/Contributions/components/updatedetail.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金出资】-获取基金信息详情
- 路径：`/fundInfo/detail?fundId=${id}`
- 描述：接口名：获取基金信息详情 | 函数：fundInfoDetail | API文件：src/api/mujijin/index.js:87 | 来源组件：src/views/fundPlat/Contributions/components/update.vue、src/views/fundPlat/reinvestProj/update.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金出资】-获取项目合同文件信息详情
- 路径：`/contractFile/detail/${id}`
- 描述：接口名：获取项目合同文件信息详情 | 函数：contractFiledetail | API文件：src/api/ei-web/projPart.js:858 | 来源组件：src/views/fundPlat/mujijin/investmentAgreement/components/update.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金出资】-获取协议编码
- 路径：`/contractFile/getCode`
- 描述：接口名：获取协议编码 | 函数：contractFilegetCode | API文件：src/api/ei-web/projPart.js:888 | 来源组件：src/views/fundPlat/mujijin/investmentAgreement/components/update.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金出资】-基金新增投资协议
- 路径：`/contractFile/addFundAggree`
- 描述：接口名：基金新增投资协议 | 函数：addFundAggree | API文件：src/api/ei-web/projPart.js:903 | 来源组件：src/views/fundPlat/mujijin/investmentAgreement/components/update.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金出资】-返投认定项目列表
- 路径：`/back/returnProjFillList`
- 描述：接口名：返投认定项目列表 | 函数：returnProjFillList | API文件：src/api/ei-web/taskFill.js:49 | 来源组件：src/views/fundPlat/reinvestProj/update.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金出资】-新增返投认定填报信息
- 路径：`/backfill/add`
- 描述：接口名：新增返投认定填报信息 | 函数：backfillAdd | API文件：src/api/mujijin/index.js:425 | 来源组件：src/views/fundPlat/reinvestProj/update.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金出资】-获取返投认定填报信息详情
- 路径：`/backfill/detail/${id}`
- 描述：接口名：获取返投认定填报信息详情 | 函数：backfillDetail | API文件：src/api/mujijin/index.js:438 | 来源组件：src/views/fundPlat/reinvestProj/update.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金出资】-投资协议数据表列表
- 路径：`/contractFile/listAggree`
- 描述：接口名：投资协议数据表列表 | 函数：contractFilelistAggree | API文件：src/api/ei-web/projPart.js:823 | 来源组件：src/views/fundPlat/mujijin/investmentAgreement/components/restockModal.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金出资】-基金信息列表
- 路径：`/fundInfo/list`
- 描述：接口名：基金信息列表 | 函数：fundInfoList | API文件：src/api/mujijin/index.js:12 | 来源组件：src/views/projPart/reinvestment/components/formPage.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金出资】-新增返投项目
- 路径：`/back/addReturnProj`
- 描述：接口名：新增返投项目 | 函数：addReturnProj | API文件：src/api/ei-web/reinvestment.js:24 | 来源组件：src/views/projPart/reinvestment/components/formPage.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金出资】-获取项目返投信息表详情
- 路径：`/back/detail`
- 描述：接口名：获取项目返投信息表详情 | 函数：detailReturnProj | API文件：src/api/ei-web/reinvestment.js:37 | 来源组件：src/views/projPart/reinvestment/components/formPage.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金出资】-项目id获取接口
- 路径：`/proj/getUID`
- 描述：接口名：项目id获取接口 | 函数：getUID | API文件：src/api/ei-web/reinvestment.js:95 | 来源组件：src/views/projPart/reinvestment/components/formPage.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金出资】-外部直投项目列表
- 路径：`/proj/directList`
- 描述：接口名：外部直投项目列表 | 函数：directList | API文件：src/api/ei-web/externalProj.js:3 | 来源组件：src/views/projPart/reinvestment/components/formPage.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金出资】-累计已投金额
- 路径：`/projDecision/sumInvestAmount`
- 描述：接口名：累计已投金额 | 函数：sumInvestAmount | API文件：src/api/ei-web/externalProj.js:77 | 来源组件：src/views/projPart/reinvestment/components/formPage.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金出资】-新增投资协议
- 路径：`/contractFile/addAggree`
- 描述：接口名：新增投资协议 | 函数：addAggree | API文件：src/api/ei-web/projPart.js:896 | 来源组件：src/views/fundPlat/mujijin/investmentAgreement/components/updateCopy.vue
- 标签：基金详情 / 基金出资
- 来源：`all_api_map.md`

## 已投子基金

### 【POST】-【基金详情】-【已投子基金】-基金里子基金列表/股权项目列表
- 路径：`/proj/projInFundList`
- 描述：接口名：基金里子基金列表/股权项目列表 | 函数：projInFundList | API文件：src/api/mujijin/index.js:376 | 来源组件：src/views/fundPlat/investSub/index.vue
- 标签：基金详情 / 已投子基金
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【已投子基金】-子基金/股权项目数据概览
- 路径：`/proj/fundOverview`
- 描述：接口名：子基金/股权项目数据概览 | 函数：fundOverview | API文件：src/api/mujijin/index.js:383 | 来源组件：src/views/fundPlat/investSub/index.vue
- 标签：基金详情 / 已投子基金
- 来源：`all_api_map.md`

## 股权项目

### 【POST】-【基金详情】-【股权项目】-基金里子基金列表/股权项目列表
- 路径：`/proj/projInFundList`
- 描述：接口名：基金里子基金列表/股权项目列表 | 函数：projInFundList | API文件：src/api/mujijin/index.js:376 | 来源组件：src/views/fundPlat/equityProj/index.vue
- 标签：基金详情 / 股权项目
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【股权项目】-子基金/股权项目数据概览
- 路径：`/proj/fundOverview`
- 描述：接口名：子基金/股权项目数据概览 | 函数：fundOverview | API文件：src/api/mujijin/index.js:383 | 来源组件：src/views/fundPlat/equityProj/index.vue
- 标签：基金详情 / 股权项目
- 来源：`all_api_map.md`

## 招商引资

### 【GET】-【基金详情】-【招商引资】-招商引资数据概览
- 路径：`/proj/attractOverview`
- 描述：接口名：招商引资数据概览 | 函数：attractOverview | API文件：src/api/mujijin/index.js:390 | 来源组件：src/views/fundPlat/attractInvestment/index.vue
- 标签：基金详情 / 招商引资
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【招商引资】-基金里招商引资项目列表
- 路径：`/proj/attractProjInFundList`
- 描述：接口名：基金里招商引资项目列表 | 函数：attractProjInFundList | API文件：src/api/mujijin/index.js:397 | 来源组件：src/views/fundPlat/attractInvestment/index.vue
- 标签：基金详情 / 招商引资
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【招商引资】-人才引进数据表列表
- 路径：`/person/list`
- 描述：接口名：人才引进数据表列表 | 函数：personList | API文件：src/api/ei-web/reinvestment.js:75 | 来源组件：src/views/fundPlat/attract/index.vue
- 标签：基金详情 / 招商引资
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【招商引资】-新增人才引进数据表
- 路径：`/person/add`
- 描述：接口名：新增人才引进数据表 | 函数：personAdd | API文件：src/api/ei-web/reinvestment.js:82 | 来源组件：src/views/fundPlat/attract/index.vue
- 标签：基金详情 / 招商引资
- 来源：`all_api_map.md`

### 【DELETE】-【基金详情】-【招商引资】-删除人才引进数据表
- 路径：`/person/delete/${id}`
- 描述：接口名：删除人才引进数据表 | 函数：personDel | API文件：src/api/ei-web/reinvestment.js:89 | 来源组件：src/views/fundPlat/attract/index.vue
- 标签：基金详情 / 招商引资
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【招商引资】-外部项目列表
- 路径：`/proj/outerList`
- 描述：接口名：外部项目列表 | 函数：outerList | API文件：src/api/ei-web/externalProj.js:201 | 来源组件：src/views/fundPlat/attract/index.vue
- 标签：基金详情 / 招商引资
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【招商引资】-基金信息列表
- 路径：`/fundInfo/list`
- 描述：接口名：基金信息列表 | 函数：fundInfoList | API文件：src/api/mujijin/index.js:12 | 来源组件：src/views/projPart/reinvestment/components/formPage.vue
- 标签：基金详情 / 招商引资
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【招商引资】-新增返投项目
- 路径：`/back/addReturnProj`
- 描述：接口名：新增返投项目 | 函数：addReturnProj | API文件：src/api/ei-web/reinvestment.js:24 | 来源组件：src/views/projPart/reinvestment/components/formPage.vue
- 标签：基金详情 / 招商引资
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【招商引资】-获取项目返投信息表详情
- 路径：`/back/detail`
- 描述：接口名：获取项目返投信息表详情 | 函数：detailReturnProj | API文件：src/api/ei-web/reinvestment.js:37 | 来源组件：src/views/projPart/reinvestment/components/formPage.vue
- 标签：基金详情 / 招商引资
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【招商引资】-项目id获取接口
- 路径：`/proj/getUID`
- 描述：接口名：项目id获取接口 | 函数：getUID | API文件：src/api/ei-web/reinvestment.js:95 | 来源组件：src/views/projPart/reinvestment/components/formPage.vue
- 标签：基金详情 / 招商引资
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【招商引资】-外部直投项目列表
- 路径：`/proj/directList`
- 描述：接口名：外部直投项目列表 | 函数：directList | API文件：src/api/ei-web/externalProj.js:3 | 来源组件：src/views/projPart/reinvestment/components/formPage.vue
- 标签：基金详情 / 招商引资
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【招商引资】-累计已投金额
- 路径：`/projDecision/sumInvestAmount`
- 描述：接口名：累计已投金额 | 函数：sumInvestAmount | API文件：src/api/ei-web/externalProj.js:77 | 来源组件：src/views/projPart/reinvestment/components/formPage.vue
- 标签：基金详情 / 招商引资
- 来源：`all_api_map.md`

## 返投项目

### 【POST】-【基金详情】-【返投项目】-基金最近一条审核成功的返投认定详情列表
- 路径：`/backfill/lastSuccessDetail`
- 描述：接口名：基金最近一条审核成功的返投认定详情列表 | 函数：lastSuccessDetail | API文件：src/api/mujijin/index.js:404 | 来源组件：src/views/fundPlat/reinvestProj/index.vue
- 标签：基金详情 / 返投项目
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【返投项目】-基金最近一条审核成功的返投认定数据预览
- 路径：`/backfill/lastSuccessOverview`
- 描述：接口名：基金最近一条审核成功的返投认定数据预览 | 函数：lastSuccessOverview | API文件：src/api/mujijin/index.js:411 | 来源组件：src/views/fundPlat/reinvestProj/index.vue
- 标签：基金详情 / 返投项目
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【返投项目】-基金信息列表
- 路径：`/fundInfo/list`
- 描述：接口名：基金信息列表 | 函数：fundInfoList | API文件：src/api/mujijin/index.js:12 | 来源组件：src/views/projPart/reinvestment/components/formPage.vue
- 标签：基金详情 / 返投项目
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【返投项目】-新增返投项目
- 路径：`/back/addReturnProj`
- 描述：接口名：新增返投项目 | 函数：addReturnProj | API文件：src/api/ei-web/reinvestment.js:24 | 来源组件：src/views/projPart/reinvestment/components/formPage.vue
- 标签：基金详情 / 返投项目
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【返投项目】-获取项目返投信息表详情
- 路径：`/back/detail`
- 描述：接口名：获取项目返投信息表详情 | 函数：detailReturnProj | API文件：src/api/ei-web/reinvestment.js:37 | 来源组件：src/views/projPart/reinvestment/components/formPage.vue
- 标签：基金详情 / 返投项目
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【返投项目】-项目id获取接口
- 路径：`/proj/getUID`
- 描述：接口名：项目id获取接口 | 函数：getUID | API文件：src/api/ei-web/reinvestment.js:95 | 来源组件：src/views/projPart/reinvestment/components/formPage.vue
- 标签：基金详情 / 返投项目
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【返投项目】-外部直投项目列表
- 路径：`/proj/directList`
- 描述：接口名：外部直投项目列表 | 函数：directList | API文件：src/api/ei-web/externalProj.js:3 | 来源组件：src/views/projPart/reinvestment/components/formPage.vue
- 标签：基金详情 / 返投项目
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【返投项目】-累计已投金额
- 路径：`/projDecision/sumInvestAmount`
- 描述：接口名：累计已投金额 | 函数：sumInvestAmount | API文件：src/api/ei-web/externalProj.js:77 | 来源组件：src/views/projPart/reinvestment/components/formPage.vue
- 标签：基金详情 / 返投项目
- 来源：`all_api_map.md`

## 基金分配

### 【POST】-【基金详情】-【基金分配】-基金分配列表
- 路径：`/accountDetail/list`
- 描述：接口名：基金分配列表 | 函数：accountDetaillist | API文件：src/api/zijijin/index.js:219 | 来源组件：src/views/fundPlat/fundallocation/index.vue
- 标签：基金详情 / 基金分配
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金分配】-详情
- 路径：`/accountDetail/totalDetail`
- 描述：接口名：详情 | 函数：accountTotal | API文件：src/api/zijijin/index.js:226 | 来源组件：src/views/fundPlat/fundallocation/index.vue
- 标签：基金详情 / 基金分配
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金分配】-删除
- 路径：`/accountDetail/delete?pkId=${id}`
- 描述：接口名：删除 | 函数：accountDetailDel | API文件：src/api/zijijin/index.js:420 | 来源组件：src/views/fundPlat/fundallocation/index.vue
- 标签：基金详情 / 基金分配
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金分配】-获取基金分配详情
- 路径：`/allocation/detailAllocation/${id}`
- 描述：接口名：获取基金分配详情 | 函数：allocationdetailAllocation | API文件：src/api/ei-web/projPart.js:1308 | 来源组件：src/views/fundPlat/fundallocation/index.vue
- 标签：基金详情 / 基金分配
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金分配】-列表
- 路径：`/inveDetail/list`
- 描述：接口名：列表 | 函数：inveDetaillist | API文件：src/api/zijijin/index.js:242 | 来源组件：src/views/fundPlat/fundallocation/components/update.vue、src/views/fundPlat/fundallocation/components/updatedetail.vue
- 标签：基金详情 / 基金分配
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金分配】-根据id获取用户基本信息
- 路径：`/getLastUserInfo`
- 描述：接口名：根据id获取用户基本信息 | 函数：getPassport | API文件：src/api/user.js:10 | 来源组件：src/views/fundPlat/fundallocation/components/update.vue、src/views/fundPlat/fundallocation/components/updatedetail.vue
- 标签：基金详情 / 基金分配
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金分配】-新增
- 路径：`/accountDetail/add`
- 描述：接口名：新增 | 函数：accountDetailAdd | API文件：src/api/ei-web/projPart.js:1239 | 来源组件：src/views/fundPlat/fundallocation/components/update.vue
- 标签：基金详情 / 基金分配
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金分配】-编辑
- 路径：`/accountDetail/update`
- 描述：接口名：编辑 | 函数：accountDetailUpdate | API文件：src/api/ei-web/projPart.js:1246 | 来源组件：src/views/fundPlat/fundallocation/components/update.vue
- 标签：基金详情 / 基金分配
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金分配】-详情
- 路径：`/accountDetail/detail?pkId=${id}`
- 描述：接口名：详情 | 函数：accountDetail | API文件：src/api/ei-web/projPart.js:1314 | 来源组件：src/views/fundPlat/fundallocation/components/update.vue、src/views/fundPlat/fundallocation/components/updatedetail.vue
- 标签：基金详情 / 基金分配
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金分配】-新增基金分配
- 路径：`/allocation/addAllocation`
- 描述：接口名：新增基金分配 | 函数：allocationaddAllocation | API文件：src/api/ei-web/projPart.js:1232 | 来源组件：src/views/fundPlat/fundallocation/components/updatedetail.vue
- 标签：基金详情 / 基金分配
- 来源：`all_api_map.md`

## 基金业绩

### 【POST】-【基金详情】-【基金业绩】-基金业绩图表
- 路径：`/performance/chart`
- 描述：接口名：基金业绩图表 | 函数：performanceChart | API文件：src/api/ei-web/fundDetail.js:360 | 来源组件：src/views/fundPlat/fundPerformance/components/lineBar2.vue、src/views/fundPlat/fundPerformance1/components/lineBar2.vue
- 标签：基金详情 / 基金业绩
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金业绩】-基金业绩列表
- 路径：`/performance/list`
- 描述：接口名：基金业绩列表 | 函数：performanceList | API文件：src/api/ei-web/fundDetail.js:323 | 来源组件：src/views/fundPlat/fundPerformance/index.vue、src/views/fundPlat/fundPerformance1/index.vue
- 标签：基金详情 / 基金业绩
- 来源：`all_api_map.md`

### 【DELETE】-【基金详情】-【基金业绩】-删除基金业绩
- 路径：`/performance/delete/${id}`
- 描述：接口名：删除基金业绩 | 函数：performanceDelete | API文件：src/api/ei-web/fundDetail.js:346 | 来源组件：src/views/fundPlat/fundPerformance/index.vue、src/views/fundPlat/fundPerformance1/index.vue
- 标签：基金详情 / 基金业绩
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金业绩】-用户列表
- 路径：`/api/user/getUserListPage`
- 描述：接口名：用户列表 | 函数：getMangerPerson | API文件：src/api/ei-web/resourcePool.js:131 | 来源组件：src/views/fundPlat/fundPerformance/index.vue、src/views/fundPlat/fundPerformance1/index.vue
- 标签：基金详情 / 基金业绩
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金业绩】-项目列表
- 路径：`/proj/list`
- 描述：接口名：项目列表 | 函数：projList | API文件：src/api/project/index.js:4 | 来源组件：src/views/fundPlat/fundPerformance/index.vue、src/views/fundPlat/fundPerformance1/index.vue
- 标签：基金详情 / 基金业绩
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【基金业绩】-新增基金业绩
- 路径：`/performance/add`
- 描述：接口名：新增基金业绩 | 函数：performanceAdd | API文件：src/api/ei-web/fundDetail.js:331 | 来源组件：src/views/fundPlat/fundPerformance/components/update.vue、src/views/fundPlat/fundPerformance1/components/update.vue
- 标签：基金详情 / 基金业绩
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金业绩】-获取基金业绩详情
- 路径：`/performance/detail/${id}`
- 描述：接口名：获取基金业绩详情 | 函数：performanceDetail | API文件：src/api/ei-web/fundDetail.js:339 | 来源组件：src/views/fundPlat/fundPerformance/components/update.vue、src/views/fundPlat/fundPerformance1/components/update.vue
- 标签：基金详情 / 基金业绩
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【基金业绩】-获取基金业绩回收金额和投资金额
- 路径：`/performance/init/?fundId=${params.id}&baseDate=${params.baseDate}`
- 描述：接口名：获取基金业绩回收金额和投资金额 | 函数：performanceInit | API文件：src/api/ei-web/fundDetail.js:353 | 来源组件：src/views/fundPlat/fundPerformance/components/update.vue、src/views/fundPlat/fundPerformance1/components/update.vue
- 标签：基金详情 / 基金业绩
- 来源：`all_api_map.md`

## 委派人员管理

### 【DELETE】-【基金详情】-【委派人员管理】-删除人员委派数据表
- 路径：`/dispatch/delete/${id}`
- 描述：接口名：删除人员委派数据表 | 函数：dispatchDelete | API文件：src/api/ei-web/personnelAssignment.js:21 | 来源组件：src/views/fundPlat/personnelAssignment/index.vue
- 标签：基金详情 / 委派人员管理
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【委派人员管理】-人员委派数据表列表
- 路径：`/dispatch/list`
- 描述：接口名：人员委派数据表列表 | 函数：dispatchList | API文件：src/api/ei-web/personnelAssignment.js:28 | 来源组件：src/views/fundPlat/personnelAssignment/index.vue
- 标签：基金详情 / 委派人员管理
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【委派人员管理】-获取人员委派数据表详情
- 路径：`/dispatch/detail/${id}`
- 描述：接口名：获取人员委派数据表详情 | 函数：dispatchDetail | API文件：src/api/ei-web/personnelAssignment.js:36 | 来源组件：src/views/fundPlat/personnelAssignment/index.vue、src/views/fundPlat/personnelAssignment/components/update.vue
- 标签：基金详情 / 委派人员管理
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【委派人员管理】-基金管理人列表
- 路径：`/fundMcInfoList`
- 描述：接口名：基金管理人列表 | 函数：fundMcInfoList | API文件：src/api/ei-web/McInfo.js:20 | 来源组件：src/views/fundPlat/personnelAssignment/index.vue
- 标签：基金详情 / 委派人员管理
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【委派人员管理】-用户列表
- 路径：`/api/user/getUserListPage`
- 描述：接口名：用户列表 | 函数：getMangerPerson | API文件：src/api/ei-web/resourcePool.js:131 | 来源组件：src/views/fundPlat/personnelAssignment/index.vue
- 标签：基金详情 / 委派人员管理
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【委派人员管理】-新增人员委派数据表
- 路径：`/dispatch/add`
- 描述：接口名：新增人员委派数据表 | 函数：dispatchAdd | API文件：src/api/ei-web/personnelAssignment.js:4 | 来源组件：src/views/fundPlat/personnelAssignment/components/update.vue
- 标签：基金详情 / 委派人员管理
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【委派人员管理】-基金信息列表
- 路径：`/fundInfo/allFundList`
- 描述：接口名：基金信息列表 | 函数：allFundList | API文件：src/api/mujijin/index.js:21 | 来源组件：src/views/fundPlat/personnelAssignment/components/update.vue
- 标签：基金详情 / 委派人员管理
- 来源：`all_api_map.md`

## 投后表决事项

### 【POST】-【基金详情】-【投后表决事项】-列表
- 路径：`/afterVote/afterList`
- 描述：接口名：列表 | 函数：afterList | API文件：src/api/ei-web/afterVote.js:10 | 来源组件：src/views/fundPlat/afterVote/index.vue
- 标签：基金详情 / 投后表决事项
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【投后表决事项】-基金-投后表决事项新增、编辑
- 路径：`/afterVote/addAfterVote`
- 描述：接口名：基金-投后表决事项新增、编辑 | 函数：addAfterVote | API文件：src/api/ei-web/afterVote.js:25 | 来源组件：src/views/fundPlat/afterVote/index.vue
- 标签：基金详情 / 投后表决事项
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投后表决事项】-基金-投后投委会详情
- 路径：`/afterVote/fundDetail/${id}`
- 描述：接口名：基金-投后投委会详情 | 函数：afterDetail | API文件：src/api/ei-web/afterVote.js:54 | 来源组件：src/views/fundPlat/afterVote/index.vue、src/views/fundPlat/afterVote/voteForm.vue
- 标签：基金详情 / 投后表决事项
- 来源：`all_api_map.md`

### 【DELETE】-【基金详情】-【投后表决事项】-删除
- 路径：`/afterVote/fundDelete/${id}`
- 描述：接口名：删除 | 函数：fundDelete | API文件：src/api/ei-web/afterVote.js:73 | 来源组件：src/views/fundPlat/afterVote/index.vue
- 标签：基金详情 / 投后表决事项
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投后表决事项】-用印申请表列表
- 路径：`/fundSeal/page`
- 描述：接口名：用印申请表列表 | 函数：fundSealPage | API文件：src/api/ei-web/afterVote.js:104 | 来源组件：src/views/fundPlat/afterVote/voteForm.vue
- 标签：基金详情 / 投后表决事项
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投后表决事项】-基金投后表决事项
- 路径：`/fund/initAfter`
- 描述：接口名：基金投后表决事项 | 函数：fundInitAfter | API文件：src/api/ei-web/afterVote.js:111 | 来源组件：src/views/fundPlat/afterVote/voteForm.vue
- 标签：基金详情 / 投后表决事项
- 来源：`all_api_map.md`

## 定期报告

### 【GET】-【基金详情】-【定期报告】-任务填报详情
- 路径：`/taskFill/detail/${id}`
- 描述：接口名：任务填报详情 | 函数：taskDetail | API文件：src/api/ei-web/taskFill.js:17 | 来源组件：src/views/fundPlat/periodicRep/index.vue
- 标签：基金详情 / 定期报告
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【定期报告】-定期分析报告分页
- 路径：`/epValueRpt/list`
- 描述：接口名：定期分析报告分页 | 函数：epValuRptList | API文件：src/api/ei-web/externalProj.js:181 | 来源组件：src/views/fundPlat/periodicRep/index.vue
- 标签：基金详情 / 定期报告
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【定期报告】-保存定期分析报告
- 路径：`/epValueRpt/add`
- 描述：接口名：保存定期分析报告 | 函数：saveEpValuRptInfo | API文件：src/api/ei-web/externalProj.js:188 | 来源组件：src/views/fundPlat/periodicRep/index.vue
- 标签：基金详情 / 定期报告
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【定期报告】-删除定期分析报告
- 路径：`/epValueRpt/delete/${id}`
- 描述：接口名：删除定期分析报告 | 函数：deleteEpValuRpt | API文件：src/api/ei-web/externalProj.js:195 | 来源组件：src/views/fundPlat/periodicRep/index.vue
- 标签：基金详情 / 定期报告
- 来源：`all_api_map.md`

## 投后管理报告

### 【POST】-【基金详情】-【投后管理报告】-投后管理报告列表
- 路径：`/afterReport/list`
- 描述：接口名：投后管理报告列表 | 函数：afterReportList | API文件：src/api/ei-web/afterReport.js:22 | 来源组件：src/views/fundPlat/afterInvestment/index.vue
- 标签：基金详情 / 投后管理报告
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【投后管理报告】-新增投后管理报告
- 路径：`/afterReport/add`
- 描述：接口名：新增投后管理报告 | 函数：afterReportAdd | API文件：src/api/ei-web/afterReport.js:48 | 来源组件：src/views/fundPlat/afterInvestment/index.vue
- 标签：基金详情 / 投后管理报告
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投后管理报告】-投后报告上次终版报告后发送知会
- 路径：`/afterReport/sendNotice?id=${id}`
- 描述：接口名：投后报告上次终版报告后发送知会 | 函数：sendNotice | API文件：src/api/ei-web/afterReport.js:55 | 来源组件：src/views/fundPlat/afterInvestment/index.vue
- 标签：基金详情 / 投后管理报告
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投后管理报告】-导出企业投后管理报告
- 路径：`/afterReport/exportCompanyReport`
- 描述：接口名：导出企业投后管理报告 | 函数：afterReportExportCompanyReport | API文件：src/api/ei-web/afterReport.js:62 | 来源组件：src/views/fundPlat/afterInvestment/index.vue
- 标签：基金详情 / 投后管理报告
- 来源：`all_api_map.md`

### 【DELETE】-【基金详情】-【投后管理报告】-删除投后管理报告
- 路径：`/afterReport/delete/${id}`
- 描述：接口名：删除投后管理报告 | 函数：afterReportDelete | API文件：src/api/ei-web/afterReport.js:72 | 来源组件：src/views/fundPlat/afterInvestment/index.vue
- 标签：基金详情 / 投后管理报告
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投后管理报告】-根据基金id获取基金投后报告
- 路径：`/afterReport/generateFund/${id}`
- 描述：接口名：根据基金id获取基金投后报告 | 函数：afterReportGenerateFund | API文件：src/api/ei-web/afterReport.js:31 | 来源组件：src/views/fundPlat/afterInvestment/voteForm.vue
- 标签：基金详情 / 投后管理报告
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投后管理报告】-获取投后管理报告详情
- 路径：`/afterReport/detail/${id}`
- 描述：接口名：获取投后管理报告详情 | 函数：afterReportDetail | API文件：src/api/ei-web/afterReport.js:39 | 来源组件：src/views/fundPlat/afterInvestment/voteForm.vue
- 标签：基金详情 / 投后管理报告
- 来源：`all_api_map.md`

## 投资协议执行情况

### 【GET】-【基金详情】-【投资协议执行情况】-协议关键条款及协议执行情况列表
- 路径：`/contractOther/list`
- 描述：接口名：协议关键条款及协议执行情况列表 | 函数：contractOtherList | API文件：src/api/ei-web/inveSituation.js:4 | 来源组件：src/views/fundPlat/inveSituation/index.vue
- 标签：基金详情 / 投资协议执行情况
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【投资协议执行情况】-新增协议关键条款及协议执行情况
- 路径：`/contractOther/add`
- 描述：接口名：新增协议关键条款及协议执行情况 | 函数：contractOtherAdd | API文件：src/api/ei-web/inveSituation.js:21 | 来源组件：src/views/fundPlat/inveSituation/index.vue
- 标签：基金详情 / 投资协议执行情况
- 来源：`all_api_map.md`

### 【DELETE】-【基金详情】-【投资协议执行情况】-删除协议关键条款
- 路径：`/contractOther/delete/${id}`
- 描述：接口名：删除协议关键条款 | 函数：contractOtherDel | API文件：src/api/ei-web/inveSituation.js:38 | 来源组件：src/views/fundPlat/inveSituation/index.vue
- 标签：基金详情 / 投资协议执行情况
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投资协议执行情况】-获取详情
- 路径：`/contractOther/detail/${id}`
- 描述：接口名：获取详情 | 函数：contractOtherDetail | API文件：src/api/ei-web/inveSituation.js:44 | 来源组件：src/views/fundPlat/inveSituation/voteForm.vue
- 标签：基金详情 / 投资协议执行情况
- 来源：`all_api_map.md`

### 【POST】-【基金详情】-【投资协议执行情况】-检查出资人是否存在
- 路径：`/contractOther/check`
- 描述：接口名：检查出资人是否存在 | 函数：contractOtherCheck | API文件：src/api/ei-web/inveSituation.js:51 | 来源组件：src/views/fundPlat/inveSituation/voteForm.vue
- 标签：基金详情 / 投资协议执行情况
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投资协议执行情况】-投资协议数据表列表
- 路径：`/contractFile/listAggree`
- 描述：接口名：投资协议数据表列表 | 函数：contractFilelistAggree | API文件：src/api/ei-web/projPart.js:823 | 来源组件：src/views/fundPlat/inveSituation/voteForm.vue
- 标签：基金详情 / 投资协议执行情况
- 来源：`all_api_map.md`

### 【GET】-【基金详情】-【投资协议执行情况】-获取项目合同文件信息详情
- 路径：`/contractFile/detail/${id}`
- 描述：接口名：获取项目合同文件信息详情 | 函数：contractFiledetail | API文件：src/api/ei-web/projPart.js:858 | 来源组件：src/views/fundPlat/inveSituation/voteForm.vue
- 标签：基金详情 / 投资协议执行情况
- 来源：`all_api_map.md`

## 文件库

### 【POST】-【基金详情】-【文件库】-变更记录列表
- 路径：`/handleRecord/list`
- 描述：接口名：变更记录列表 | 函数：recordList | API文件：src/api/mujijin/index.js:309 | 来源组件：src/views/fundPlat/mujijin/component/baseChangeRecord.vue
- 标签：基金详情 / 文件库
- 来源：`all_api_map.md`


# 资源池

### 【POST】-【项目管理】-【资源池】-资源池列表导出
- 路径：`/back/resourceListExport`
- 描述：接口名：资源池列表导出 | 函数：resourceListExport | API文件：src/api/ei-web/resourcePool.js:77 | 来源组件：src/views/ResourcePool/index.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【POST】-【项目管理】-【资源池】-新增资源池
- 路径：`/back/addResouce`
- 描述：接口名：新增资源池 | 函数：addResouce | API文件：src/api/ei-web/resourcePool.js:155 | 来源组件：src/views/ResourcePool/components/DialogueForm.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【GET】-【项目管理】-【资源池】-获取项目返投信息表详情
- 路径：`/back/detail`
- 描述：接口名：获取项目返投信息表详情 | 函数：detailReturnProj | API文件：src/api/ei-web/reinvestment.js:37 | 来源组件：src/views/ResourcePool/components/DialogueForm.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【DELETE】-【项目管理】-【资源池】-删除资源池
- 路径：`/proj/deletePool/${id}`
- 描述：接口名：删除资源池 | 函数：deleteProject | API文件：src/api/ei-web/resourcePool.js:19 | 来源组件：src/views/ResourcePool/components/ProjectList.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【GET】-【项目管理】-【资源池】-获取入库申请企业信息
- 路径：`/proj/companyInfo/${enterpriseId}`
- 描述：接口名：获取入库申请企业信息 | 函数：getStockInfo | API文件：src/api/ei-web/resourcePool.js:26 | 来源组件：src/views/ResourcePool/components/ProjectList.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【POST】-【项目管理】-【资源池】-资源池申请列表
- 路径：`/proj/applyList`
- 描述：接口名：资源池申请列表 | 函数：getResourceList | API文件：src/api/ei-web/resourcePool.js:122 | 来源组件：src/views/ResourcePool/components/ProjectList.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【POST】-【项目管理】-【资源池】-资源池列表
- 路径：`/back/resourceList`
- 描述：接口名：资源池列表 | 函数：BackListData | API文件：src/api/ei-web/resourcePool.js:148 | 来源组件：src/views/ResourcePool/components/ProjectList.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【DELETE】-【项目管理】-【资源池】-资源池删除
- 路径：`/back/deletePool/${id}`
- 描述：接口名：资源池删除 | 函数：deletePool | API文件：src/api/ei-web/resourcePool.js:162 | 来源组件：src/views/ResourcePool/components/ProjectList.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【POST】-【项目管理】-【资源池】-资源池入库申请
- 路径：`/back/addPoolApply`
- 描述：接口名：资源池入库申请 | 函数：addPoolApply | API文件：src/api/ei-web/resourcePool.js:182 | 来源组件：src/views/ResourcePool/components/ProjectList.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【GET】-【项目管理】-【资源池】-用户列表
- 路径：`/api/user/getUserListPage`
- 描述：接口名：用户列表 | 函数：getMangerPerson | API文件：src/api/ei-web/resourcePool.js:131 | 来源组件：src/views/ResourcePool/components/FormPage.vue、src/views/ResourcePool/components/ProjectStock.vue、src/views/ResourcePool/components/detail.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【POST】-【项目管理】-【资源池】-项目出资主体列表
- 路径：`/back/innovateFund`
- 描述：接口名：项目出资主体列表 | 函数：innovateFund | API文件：src/api/ei-web/resourcePool.js:168 | 来源组件：src/views/ResourcePool/components/FormPage.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【POST】-【项目管理】-【资源池】-不属于杭州市内的项目
- 路径：`/proj/notInHZList`
- 描述：接口名：不属于杭州市内的项目 | 函数：notInHZList | API文件：src/api/ei-web/externalProj.js:10 | 来源组件：src/views/ResourcePool/components/FormPage.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【GET】-【项目管理】-【资源池】-累计已投金额
- 路径：`/projDecision/sumInvestAmount`
- 描述：接口名：累计已投金额 | 函数：sumInvestAmount | API文件：src/api/ei-web/externalProj.js:77 | 来源组件：src/views/ResourcePool/components/FormPage.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【POST】-【项目管理】-【资源池】-项目出资主体列表
- 路径：`/proj/funderList`
- 描述：接口名：项目出资主体列表 | 函数：getfundInfo | API文件：src/api/ei-web/resourcePool.js:43 | 来源组件：src/views/ResourcePool/components/ProjectStock.vue、src/views/ResourcePool/components/detail.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【DELETE】-【项目管理】-【资源池】-删除基金走访/项目跟踪接口
- 路径：`/track/delete`
- 描述：接口名：删除基金走访/项目跟踪接口 | 函数：trackDel | API文件：src/api/mujijin/index.js:368 | 来源组件：src/views/ResourcePool/components/trackRecord/trackForm.vue、src/views/ResourcePool/components/trackRecord/list.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【POST】-【项目管理】-【资源池】-项目跟踪
- 路径：`/track/synergyProjList`
- 描述：接口名：项目跟踪 | 函数：trackProjList | API文件：src/api/mujijin/index.js:332 | 来源组件：src/views/ResourcePool/components/trackRecord/list.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【GET】-【项目管理】-【资源池】-根据id获取用户基本信息
- 路径：`/getLastUserInfo`
- 描述：接口名：根据id获取用户基本信息 | 函数：getPassport | API文件：src/api/user.js:10 | 来源组件：src/views/ResourcePool/components/trackRecord/components/update.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【POST】-【项目管理】-【资源池】-新增基金走访/项目跟踪、资源池走访
- 路径：`/track/add`
- 描述：接口名：新增基金走访/项目跟踪、资源池走访 | 函数：trackAdd | API文件：src/api/mujijin/index.js:341 | 来源组件：src/views/ResourcePool/components/trackRecord/components/update.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【POST】-【项目管理】-【资源池】-修改基金走访/项目跟踪接口
- 路径：`/track/update`
- 描述：接口名：修改基金走访/项目跟踪接口 | 函数：trackUpdate | API文件：src/api/mujijin/index.js:350 | 来源组件：src/views/ResourcePool/components/trackRecord/components/update.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

### 【GET】-【项目管理】-【资源池】-获取基金走访/项目跟踪接口详情
- 路径：`/track/detail`
- 描述：接口名：获取基金走访/项目跟踪接口详情 | 函数：trackDetail | API文件：src/api/mujijin/index.js:359 | 来源组件：src/views/ResourcePool/components/trackRecord/components/update.vue
- 标签：PreProject / PreProject
- 来源：`all_api_map.md`

# 项目管理

## 项目投前管理

### 【POST】-【项目管理】-【项目投前管理】-投前项目列表
- 路径：`/back/preProjList`
- 描述：接口名：投前项目列表 | 函数：preProjList | API文件：src/api/project/index.js:11 | 来源组件：src/views/projPart/projList/index.vue
- 标签：ProjectManage / 项目投前管理
- 来源：`all_api_map.md`

### 【POST】-【项目管理】-【项目投前管理】-投后出资主体列表
- 路径：`/afterFunder/list`
- 描述：接口名：投后出资主体列表 | 函数：afterFunderList | API文件：src/api/ei-web/resourcePool.js:50 | 来源组件：src/views/projPart/projList/index.vue
- 标签：ProjectManage / 项目投前管理
- 来源：`all_api_map.md`

### 【DELETE】-【项目管理】-【项目投前管理】-删除项目信息
- 路径：`/proj/delete/${params.id}`
- 描述：接口名：删除项目信息 | 函数：projDel | API文件：src/api/project/index.js:110 | 来源组件：src/views/projPart/projList/card/index.vue
- 标签：ProjectManage / 项目投前管理
- 来源：`all_api_map.md`

### 【PUT】-【项目管理】-【项目投前管理】-更新项目状态
- 路径：`/proj/updateProjStatus`
- 描述：接口名：更新项目状态 | 函数：updateProjStatus | API文件：src/api/project/index.js:239 | 来源组件：src/views/projPart/projList/card/index.vue
- 标签：ProjectManage / 项目投前管理
- 来源：`all_api_map.md`

### 【POST】-【项目管理】-【项目投前管理】-保存基金注销详细信息
- 路径：`/projStop/save`
- 描述：接口名：保存基金注销详细信息 | 函数：saveStop | API文件：src/api/project/index.js:247 | 来源组件：src/views/projPart/projList/card/index.vue
- 标签：ProjectManage / 项目投前管理
- 来源：`all_api_map.md`

### 【POST】-【项目管理】-【项目投前管理】-暂缓恢复
- 路径：`/projStop/recover`
- 描述：接口名：暂缓恢复 | 函数：recoverStop | API文件：src/api/project/index.js:255 | 来源组件：src/views/projPart/projList/card/index.vue
- 标签：ProjectManage / 项目投前管理
- 来源：`all_api_map.md`

### 【POST】-【项目管理】-【项目投前管理】-项目新增/更新/申请入库
- 路径：`/proj/addProj`
- 描述：接口名：项目新增/更新/申请入库 | 函数：projInfoSave | API文件：src/api/project/index.js:53 | 来源组件：src/views/projPart/projList/Modify.vue
- 标签：ProjectManage / 项目投前管理
- 来源：`all_api_map.md`

### 【GET】-【项目管理】-【项目投前管理】-获取项目详情
- 路径：`/proj/detail/${id}`
- 描述：接口名：获取项目详情 | 函数：projInfoDetail | API文件：src/api/project/index.js:62 | 来源组件：src/views/projPart/projList/Modify.vue
- 标签：ProjectManage / 项目投前管理
- 来源：`all_api_map.md`

### 【GET】-【项目管理】-【项目投前管理】-查询战略性新兴产业
- 路径：`/commTNew/getCommTNewList?id=${id}`
- 描述：接口名：查询战略性新兴产业 | 函数：getCommTNewList | API文件：src/api/zijijin/index.js:768 | 来源组件：src/views/projPart/projList/Modify.vue
- 标签：ProjectManage / 项目投前管理
- 来源：`all_api_map.md`

## 项目投后管理

### 【POST】-【项目管理】-【项目投后管理】-企业维度列表
- 路径：`/proj/afterList`
- 描述：接口名：企业维度列表 | 函数：projafterList | API文件：src/api/project/index.js:38 | 来源组件：src/views/projPart/projList/enterprise.vue
- 标签：ProjectManage / 项目投后管理
- 来源：`all_api_map.md`

### 【POST】-【项目管理】-【项目投后管理】-投后出资主体列表
- 路径：`/afterFunder/list`
- 描述：接口名：投后出资主体列表 | 函数：afterFunderList | API文件：src/api/ei-web/resourcePool.js:50 | 来源组件：src/views/projPart/projList/enterprise.vue
- 标签：ProjectManage / 项目投后管理
- 来源：`all_api_map.md`

### 【POST】-【项目管理】-【项目投后管理】-项目新增/更新/申请入库
- 路径：`/proj/addProj`
- 描述：接口名：项目新增/更新/申请入库 | 函数：projInfoSave | API文件：src/api/project/index.js:53 | 来源组件：src/views/projPart/projList/Modify.vue
- 标签：ProjectManage / 项目投后管理
- 来源：`all_api_map.md`

### 【GET】-【项目管理】-【项目投后管理】-获取项目详情
- 路径：`/proj/detail/${id}`
- 描述：接口名：获取项目详情 | 函数：projInfoDetail | API文件：src/api/project/index.js:62 | 来源组件：src/views/projPart/projList/Modify.vue
- 标签：ProjectManage / 项目投后管理
- 来源：`all_api_map.md`

### 【GET】-【项目管理】-【项目投后管理】-查询战略性新兴产业
- 路径：`/commTNew/getCommTNewList?id=${id}`
- 描述：接口名：查询战略性新兴产业 | 函数：getCommTNewList | API文件：src/api/zijijin/index.js:768 | 来源组件：src/views/projPart/projList/Modify.vue
- 标签：ProjectManage / 项目投后管理
- 来源：`all_api_map.md`


## 投前管理基本信息

### 【POST】-【投前管理详情】-【基本信息】-资源池入库申请
- 路径：`/back/addPoolApply`
- 描述：接口名：资源池入库申请 | 函数：addPoolApply | API文件：src/api/ei-web/resourcePool.js:182 | 来源组件：src/views/projPart/projInfo/index.vue
- 标签：投前管理详情 / 基本信息
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【基本信息】-项目出资主体列表
- 路径：`/proj/funderList`
- 描述：接口名：项目出资主体列表 | 函数：getfundInfo | API文件：src/api/ei-web/resourcePool.js:43 | 来源组件：src/views/ResourcePool/components/ProjectStock.vue
- 标签：投前管理详情 / 基本信息
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【基本信息】-用户列表
- 路径：`/api/user/getUserListPage`
- 描述：接口名：用户列表 | 函数：getMangerPerson | API文件：src/api/ei-web/resourcePool.js:131 | 来源组件：src/views/ResourcePool/components/ProjectStock.vue、src/views/ResourcePool/components/FormPage.vue
- 标签：投前管理详情 / 基本信息
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【基本信息】-新增资源池
- 路径：`/back/addResouce`
- 描述：接口名：新增资源池 | 函数：addResouce | API文件：src/api/ei-web/resourcePool.js:155 | 来源组件：src/views/ResourcePool/components/DialogueForm.vue
- 标签：投前管理详情 / 基本信息
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【基本信息】-获取项目返投信息表详情
- 路径：`/back/detail`
- 描述：接口名：获取项目返投信息表详情 | 函数：detailReturnProj | API文件：src/api/ei-web/reinvestment.js:37 | 来源组件：src/views/ResourcePool/components/DialogueForm.vue
- 标签：投前管理详情 / 基本信息
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【基本信息】-项目出资主体列表
- 路径：`/back/innovateFund`
- 描述：接口名：项目出资主体列表 | 函数：innovateFund | API文件：src/api/ei-web/resourcePool.js:168 | 来源组件：src/views/ResourcePool/components/FormPage.vue
- 标签：投前管理详情 / 基本信息
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【基本信息】-不属于杭州市内的项目
- 路径：`/proj/notInHZList`
- 描述：接口名：不属于杭州市内的项目 | 函数：notInHZList | API文件：src/api/ei-web/externalProj.js:10 | 来源组件：src/views/ResourcePool/components/FormPage.vue
- 标签：投前管理详情 / 基本信息
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【基本信息】-累计已投金额
- 路径：`/projDecision/sumInvestAmount`
- 描述：接口名：累计已投金额 | 函数：sumInvestAmount | API文件：src/api/ei-web/externalProj.js:77 | 来源组件：src/views/ResourcePool/components/FormPage.vue
- 标签：投前管理详情 / 基本信息
- 来源：`all_api_map.md`

## 专项子基金

### 【GET】-【投前管理详情】-【专项子基金】-获取基金信息详情
- 路径：`/fundInfo/subDetail`
- 描述：接口名：获取基金信息详情 | 函数：childFundDetail | API文件：src/api/zijijin/index.js:37 | 来源组件：src/views/projPart/childFund/index.vue
- 标签：投前管理详情 / 专项子基金
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【专项子基金】-用户列表
- 路径：`/api/user/getUserListPage`
- 描述：接口名：用户列表 | 函数：getMangerPerson | API文件：src/api/ei-web/resourcePool.js:131 | 来源组件：src/views/projPart/childFund/View.vue、src/views/projPart/childFund/Modify.vue
- 标签：投前管理详情 / 专项子基金
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【专项子基金】-新增基金信息
- 路径：`/fundInfo/add`
- 描述：接口名：新增基金信息 | 函数：fundInfoSave | API文件：src/api/mujijin/index.js:71 | 来源组件：src/views/projPart/childFund/View.vue
- 标签：投前管理详情 / 专项子基金
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【专项子基金】-获取基金信息详情
- 路径：`/fundInfo/detail?fundId=${id}`
- 描述：接口名：获取基金信息详情 | 函数：fundInfoDetail | API文件：src/api/mujijin/index.js:87 | 来源组件：src/views/projPart/childFund/View.vue、src/views/projPart/childFund/Modify.vue
- 标签：投前管理详情 / 专项子基金
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【专项子基金】-基金管理人列表
- 路径：`/fundMcInfoList`
- 描述：接口名：基金管理人列表 | 函数：fundMcInfoList | API文件：src/api/ei-web/McInfo.js:20 | 来源组件：src/views/projPart/childFund/View.vue、src/views/projPart/childFund/Modify.vue
- 标签：投前管理详情 / 专项子基金
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【专项子基金】-基金信息列表
- 路径：`/fundInfo/list`
- 描述：接口名：基金信息列表 | 函数：fundInfoList | API文件：src/api/mujijin/index.js:12 | 来源组件：src/views/projPart/childFund/Modify.vue
- 标签：投前管理详情 / 专项子基金
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【专项子基金】-项目出资主体列表
- 路径：`/proj/funderList`
- 描述：接口名：项目出资主体列表 | 函数：projfunderList | API文件：src/api/mujijin/index.js:63 | 来源组件：src/views/projPart/childFund/Modify.vue
- 标签：投前管理详情 / 专项子基金
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【专项子基金】-修改专项子基金
- 路径：`/fundInfo/addSubFund`
- 描述：接口名：修改专项子基金 | 函数：addSubFund | API文件：src/api/mujijin/index.js:79 | 来源组件：src/views/projPart/childFund/Modify.vue
- 标签：投前管理详情 / 专项子基金
- 来源：`all_api_map.md`

## 账户信息

### 【GET】-【投前管理详情】-【账户信息】-获取银行信息表详情
- 路径：`/bank/detail/${id}`
- 描述：接口名：获取银行信息表详情 | 函数：bankDetail | API文件：src/api/ei-web/accountInfo.js:24 | 来源组件：src/views/fundPlat/AccountInfo/components/dialog.vue
- 标签：投前管理详情 / 账户信息
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【账户信息】-新增银行信息表
- 路径：`/bank/add`
- 描述：接口名：新增银行信息表 | 函数：bankAdd | API文件：src/api/ei-web/accountInfo.js:31 | 来源组件：src/views/fundPlat/AccountInfo/components/dialog.vue
- 标签：投前管理详情 / 账户信息
- 来源：`all_api_map.md`

## 合伙人信息

### 【POST】-【投前管理详情】-【合伙人信息】-列表
- 路径：`/inveDetail/list`
- 描述：接口名：列表 | 函数：inveDetaillist | API文件：src/api/zijijin/index.js:242 | 来源组件：src/views/fundPlat/InvestorInformation/index.vue
- 标签：投前管理详情 / 合伙人信息
- 来源：`all_api_map.md`

### 【DELETE】-【投前管理详情】-【合伙人信息】-删除
- 路径：`/inveDetail/delete/${id}`
- 描述：接口名：删除 | 函数：inveDetaildelete | API文件：src/api/zijijin/index.js:426 | 来源组件：src/views/fundPlat/InvestorInformation/index.vue
- 标签：投前管理详情 / 合伙人信息
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【合伙人信息】-列表合计
- 路径：`/inveDetail/totalDetail/${fundId}`
- 描述：接口名：列表合计 | 函数：totalDetail | API文件：src/api/zijijin/index.js:775 | 来源组件：src/views/fundPlat/InvestorInformation/index.vue
- 标签：投前管理详情 / 合伙人信息
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【合伙人信息】-出资人信息列表
- 路径：`/inveInfo/inveInfoList`
- 描述：接口名：出资人信息列表 | 函数：inveInfoList | API文件：src/api/ei-web/inveManage.js:4 | 来源组件：src/views/fundPlat/InvestorInformation/index.vue、src/views/fundPlat/InvestorInformation/components/update.vue、src/views/fundPlat/InvestorInformation/components/updatedetail.vue
- 标签：投前管理详情 / 合伙人信息
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【合伙人信息】-新增
- 路径：`/inveDetail/add`
- 描述：接口名：新增 | 函数：inveDetailadd | API文件：src/api/ei-web/projPart.js:1260 | 来源组件：src/views/fundPlat/InvestorInformation/index.vue、src/views/fundPlat/InvestorInformation/components/update.vue、src/views/fundPlat/InvestorInformation/components/updatedetail.vue
- 标签：投前管理详情 / 合伙人信息
- 来源：`all_api_map.md`

## 项目立项

### 【POST】-【投前管理详情】-【项目立项】-项目立项列表
- 路径：`/meetingDetail/projAppList`
- 描述：接口名：项目立项列表 | 函数：meetingDetailProjAppList | API文件：src/api/zijijin/index.js:157 | 来源组件：src/views/projPart/fundestablishment/index.vue
- 标签：投前管理详情 / 项目立项
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【项目立项】-项目立项详情
- 路径：`/meetingDetail/projAppDetail/${detailId}`
- 描述：接口名：项目立项详情 | 函数：meetingDetailprojMeetingDetail | API文件：src/api/zijijin/index.js:171 | 来源组件：src/views/projPart/fundestablishment/index.vue、src/views/projPart/fundestablishment/components/update.vue
- 标签：投前管理详情 / 项目立项
- 来源：`all_api_map.md`

### 【DELETE】-【投前管理详情】-【项目立项】-议案删除
- 路径：`/meetingDetail/delete/${detailId}`
- 描述：接口名：议案删除 | 函数：meetingDetailprojMeetingDelete | API文件：src/api/zijijin/index.js:177 | 来源组件：src/views/projPart/fundestablishment/index.vue
- 标签：投前管理详情 / 项目立项
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【项目立项】-返回基本信息
- 路径：`/backUp/getBaseInfo?businessId=${businessId}&businessType=${businessType}`
- 描述：接口名：返回基本信息 | 函数：backUpgetBaseInfo | API文件：src/api/ei-web/projPart.js:93 | 来源组件：src/views/projPart/fundestablishment/index.vue、src/views/projPart/fundestablishment/components/update.vue、src/views/projPart/fundestablishment/components/updatedetail.vue
- 标签：投前管理详情 / 项目立项
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【项目立项】-获取会议管理-会议结果-会议结果录入详情
- 路径：`/result/detailInfo`
- 描述：接口名：获取会议管理-会议结果-会议结果录入详情 | 函数：resultDetail | API文件：src/api/ei-web/projPart.js:244 | 来源组件：src/views/projPart/fundestablishment/index.vue
- 标签：投前管理详情 / 项目立项
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【项目立项】-根据id获取用户基本信息
- 路径：`/getLastUserInfo`
- 描述：接口名：根据id获取用户基本信息 | 函数：getPassport | API文件：src/api/user.js:10 | 来源组件：src/views/projPart/fundestablishment/components/update.vue、src/views/projPart/fundestablishment/components/updatedetail.vue
- 标签：投前管理详情 / 项目立项
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【项目立项】-基本信息保存接口
- 路径：`/backUp/saveBaseInfo`
- 描述：接口名：基本信息保存接口 | 函数：backUpsaveBaseInfo | API文件：src/api/ei-web/projPart.js:78 | 来源组件：src/views/projPart/fundestablishment/components/update.vue、src/views/projPart/fundestablishment/components/updatedetail.vue
- 标签：投前管理详情 / 项目立项
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【项目立项】-项目出资主体列表
- 路径：`/proj/funderList`
- 描述：接口名：项目出资主体列表 | 函数：getfundInfo | API文件：src/api/ei-web/resourcePool.js:43 | 来源组件：src/views/projPart/fundestablishment/components/update.vue
- 标签：投前管理详情 / 项目立项
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【项目立项】-新增项目立项
- 路径：`/meetingDetail/addProjApp`
- 描述：接口名：新增项目立项 | 函数：meetingDetailaddProjApp | API文件：src/api/zijijin/index.js:164 | 来源组件：src/views/projPart/fundestablishment/components/update.vue
- 标签：投前管理详情 / 项目立项
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【项目立项】-会议案名称获取接口
- 路径：`/meetingDetail/generateName?businessId=${projId}&meetingType=${meetingType}`
- 描述：接口名：会议案名称获取接口 | 函数：meetingDetailgenerateName | API文件：src/api/ei-web/projPart.js:58 | 来源组件：src/views/projPart/fundestablishment/components/updatedetail.vue
- 标签：投前管理详情 / 项目立项
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【项目立项】-基金立项详情/预审会、投决会
- 路径：`/meetingDetail/fundMeetingDetail?detailId=${detailId}&inveId=${inveId`
- 描述：项目立项
- 标签：投前管理详情 / 项目立项
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【项目立项】-新增基金立项
- 路径：`/meetingDetail/addFundApp`
- 描述：接口名：新增基金立项 | 函数：meetingDetailaddFundApp | API文件：src/api/ei-web/projPart.js:1188 | 来源组件：src/views/projPart/fundestablishment/components/updatedetail.vue
- 标签：投前管理详情 / 项目立项
- 来源：`all_api_map.md`

## 项目尽调

### 【POST】-【投前管理详情】-【项目尽调】-项目尽调列表
- 路径：`/surveyPlan/list`
- 描述：接口名：项目尽调列表 | 函数：list | API文件：src/api/ei-web/surveyPlan.js:3 | 来源组件：src/views/projPart/investigate/index.vue
- 标签：投前管理详情 / 项目尽调
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【项目尽调】-项目尽调新增
- 路径：`/surveyPlan/add`
- 描述：接口名：项目尽调新增 | 函数：add | API文件：src/api/ei-web/surveyPlan.js:18 | 来源组件：src/views/projPart/investigate/index.vue
- 标签：投前管理详情 / 项目尽调
- 来源：`all_api_map.md`

### 【DELETE】-【投前管理详情】-【项目尽调】-项目尽调删除
- 路径：`/surveyPlan/delete/${id}`
- 描述：接口名：项目尽调删除 | 函数：del | API文件：src/api/ei-web/surveyPlan.js:26 | 来源组件：src/views/projPart/investigate/index.vue
- 标签：投前管理详情 / 项目尽调
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【项目尽调】-获取项目尽调详情
- 路径：`/surveyPlan/detail/${id}`
- 描述：接口名：获取项目尽调详情 | 函数：detail | API文件：src/api/ei-web/surveyPlan.js:11 | 来源组件：src/views/projPart/investigate/form.vue
- 标签：投前管理详情 / 项目尽调
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【项目尽调】-用户列表
- 路径：`/api/user/getUserListPage`
- 描述：接口名：用户列表 | 函数：getMangerPerson | API文件：src/api/ei-web/resourcePool.js:131 | 来源组件：src/views/projPart/investigate/form.vue
- 标签：投前管理详情 / 项目尽调
- 来源：`all_api_map.md`

## 预审会

### 【POST】-【投前管理详情】-【预审会】-项目预审会投决会列表
- 路径：`/meetingDetail/projMeetingList`
- 描述：接口名：项目预审会投决会列表 | 函数：meetingDetailProjList | API文件：src/api/zijijin/index.js:136 | 来源组件：src/views/projPart/projInveMeeting/index.vue
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【预审会】-基金议案详情
- 路径：`/meetingDetail/fundMeetingDelete?detailId=${id}`
- 描述：接口名：基金议案详情 | 函数：meetingDetailfundMeetingDelete | API文件：src/api/zijijin/index.js:384 | 来源组件：src/views/projPart/projInveMeeting/index.vue
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【预审会】-返回基本信息
- 路径：`/backUp/getBaseInfo?businessId=${businessId}&businessType=${businessType}`
- 描述：接口名：返回基本信息 | 函数：backUpgetBaseInfo | API文件：src/api/ei-web/projPart.js:93 | 来源组件：src/views/projPart/projInveMeeting/index.vue、src/views/projPart/projInveMeeting/components/update.vue、src/views/projPart/projInveMeeting/components/updatedetail.vue、src/views/projPart/projInveMeeting/components/feedback.vue
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【预审会】-项目预审会、投决会
- 路径：`/meetingDetail/projMeetingDetail?detailId=${detailId}&inveId=${inveId`
- 描述：预审会
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【预审会】-获取会议管理-会议结果-会议结果录入详情
- 路径：`/result/detailInfo`
- 描述：接口名：获取会议管理-会议结果-会议结果录入详情 | 函数：resultDetail | API文件：src/api/ei-web/projPart.js:244 | 来源组件：src/views/projPart/projInveMeeting/index.vue
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【预审会】-根据id获取用户基本信息
- 路径：`/getLastUserInfo`
- 描述：接口名：根据id获取用户基本信息 | 函数：getPassport | API文件：src/api/user.js:10 | 来源组件：src/views/projPart/projInveMeeting/components/update.vue、src/views/projPart/projInveMeeting/components/updatedetail.vue
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【预审会】-基本信息保存接口
- 路径：`/backUp/saveBaseInfo`
- 描述：接口名：基本信息保存接口 | 函数：backUpsaveBaseInfo | API文件：src/api/ei-web/projPart.js:78 | 来源组件：src/views/projPart/projInveMeeting/components/update.vue
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【预审会】-基金预审会的最新审核的数据
- 路径：`/meetingDetail/initMeetingDetail`
- 描述：接口名：基金预审会的最新审核的数据 | 函数：initMeetingDetail | API文件：src/api/ei-web/projPart.js:117 | 来源组件：src/views/projPart/projInveMeeting/components/update.vue
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【预审会】-获取当前登录人的部门总监
- 路径：`/meetingDetail/getDeptManager`
- 描述：接口名：获取当前登录人的部门总监 | 函数：meetingDetailgetDeptManager | API文件：src/api/ei-web/projPart.js:1146 | 来源组件：src/views/projPart/projInveMeeting/components/update.vue
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【预审会】-项目保存预审会
- 路径：`/meetingDetail/addProjMeeting`
- 描述：接口名：项目保存预审会 | 函数：meetingDetailaddProjMeeting | API文件：src/api/ei-web/projPart.js:1160 | 来源组件：src/views/projPart/projInveMeeting/components/update.vue
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【预审会】-项目出资主体列表
- 路径：`/proj/funderList`
- 描述：接口名：项目出资主体列表 | 函数：getfundInfo | API文件：src/api/ei-web/resourcePool.js:43 | 来源组件：src/views/projPart/projInveMeeting/components/update.vue
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【预审会】-获取基金信息详情
- 路径：`/fundInfo/detail?fundId=${id}`
- 描述：接口名：获取基金信息详情 | 函数：fundInfoDetail | API文件：src/api/mujijin/index.js:87 | 来源组件：src/views/projPart/projInveMeeting/components/updatedetail.vue
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【预审会】-列表
- 路径：`/inveDetail/list`
- 描述：接口名：列表 | 函数：inveDetaillist | API文件：src/api/zijijin/index.js:242 | 来源组件：src/views/projPart/projInveMeeting/components/updatedetail.vue
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【预审会】-会议案名称获取接口
- 路径：`/meetingDetail/generateName?businessId=${projId}&meetingType=${meetingType}`
- 描述：接口名：会议案名称获取接口 | 函数：meetingDetailgenerateName | API文件：src/api/ei-web/projPart.js:58 | 来源组件：src/views/projPart/projInveMeeting/components/updatedetail.vue
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【预审会】-基金立项详情/预审会、投决会
- 路径：`/meetingDetail/fundMeetingDetail?detailId=${detailId}&inveId=${inveId`
- 描述：预审会
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【预审会】-会议管理获取详情
- 路径：`/investMeeting/detail/?detailId=${detailId}&meetingId=${meetingId}`
- 描述：接口名：会议管理获取详情 | 函数：investMeetingdetail | API文件：src/api/ei-web/projPart.js:192 | 来源组件：src/views/projPart/projInveMeeting/components/updatedetail.vue、src/views/projPart/projInveMeeting/components/feedback.vue
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【预审会】-获取议案价值与风险判断表详情
- 路径：`/meetingDetail/riskDeatil?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}&inveId=${inveId}`
- 描述：接口名：获取议案价值与风险判断表详情 | 函数：meetingDetailriskDeatil | API文件：src/api/ei-web/projPart.js:157 | 来源组件：src/views/projPart/projInveMeeting/components/feedback.vue
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【预审会】-获取财务信息
- 路径：`/meetingDetail/financeDeatil?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}&inveId=${inveId}`
- 描述：接口名：获取财务信息 | 函数：meetingDetailfinanceDeatil | API文件：src/api/ei-web/projPart.js:169 | 来源组件：src/views/projPart/projInveMeeting/components/feedback.vue
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【预审会】-获取拟定主要条款信息
- 路径：`/meetingDetail/termsDeatil?businessId=${businessId}&detailId=${detailId}&meetingType=${meetingType}&inveId=${inveId}`
- 描述：接口名：获取拟定主要条款信息 | 函数：meetingDetailtermsDeatil | API文件：src/api/ei-web/projPart.js:175 | 来源组件：src/views/projPart/projInveMeeting/components/feedback.vue
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【预审会】-基金投资决策结果反馈
- 路径：`/meetingDetail/resultFeedBack`
- 描述：接口名：基金投资决策结果反馈 | 函数：meetingDetailresultFeedBack | API文件：src/api/ei-web/projPart.js:237 | 来源组件：src/views/projPart/projInveMeeting/components/feedback.vue
- 标签：投前管理详情 / 预审会
- 来源：`all_api_map.md`

## 支委会

### 【GET】-【投前管理详情】-【支委会】-会议公共接分页
- 路径：`/meetingDetail/allMeetingList`
- 描述：接口名：会议公共接分页 | 函数：allMeetingList | API文件：src/api/mujijin/index.js:445 | 来源组件：src/views/fundPlat/meetingCollection/index.vue、src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 支委会
- 来源：`all_api_map.md`

### 【DELETE】-【投前管理详情】-【支委会】-删除会议
- 路径：`/meetingDetail/deleteAllMeeting`
- 描述：接口名：删除会议 | 函数：deleteAllMeeting | API文件：src/api/mujijin/index.js:461 | 来源组件：src/views/fundPlat/meetingCollection/index.vue
- 标签：投前管理详情 / 支委会
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【支委会】-会议公共接口线新增
- 路径：`/meetingDetail/addAllMeeting`
- 描述：接口名：会议公共接口线新增 | 函数：addAllMeeting | API文件：src/api/mujijin/index.js:453 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 支委会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【支委会】-会议公共接口
- 路径：`/investMeeting/meetingDetail`
- 描述：接口名：会议公共接口 | 函数：meetingDetail | API文件：src/api/mujijin/index.js:468 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 支委会
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【支委会】-基金议案列表
- 路径：`/meetingDetail/fundMeetingList`
- 描述：接口名：基金议案列表 | 函数：meetingDetailfundMeetingList | API文件：src/api/zijijin/index.js:128 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 支委会
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【支委会】-项目预审会投决会列表
- 路径：`/meetingDetail/projMeetingList`
- 描述：接口名：项目预审会投决会列表 | 函数：meetingDetailProjList | API文件：src/api/zijijin/index.js:136 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 支委会
- 来源：`all_api_map.md`

## 投审会

### 【POST】-【投前管理详情】-【投审会】-项目预审会投决会列表
- 路径：`/meetingDetail/projMeetingList`
- 描述：接口名：项目预审会投决会列表 | 函数：meetingDetailProjList | API文件：src/api/zijijin/index.js:136 | 来源组件：src/views/projPart/projInveVoteMeeting/index.vue
- 标签：投前管理详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【投审会】-基金议案详情
- 路径：`/meetingDetail/fundMeetingDelete?detailId=${id}`
- 描述：接口名：基金议案详情 | 函数：meetingDetailfundMeetingDelete | API文件：src/api/zijijin/index.js:384 | 来源组件：src/views/projPart/projInveVoteMeeting/index.vue
- 标签：投前管理详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【投审会】-返回基本信息
- 路径：`/backUp/getBaseInfo?businessId=${businessId}&businessType=${businessType}`
- 描述：接口名：返回基本信息 | 函数：backUpgetBaseInfo | API文件：src/api/ei-web/projPart.js:93 | 来源组件：src/views/projPart/projInveVoteMeeting/index.vue、src/views/projPart/projInveVoteMeeting/components/update.vue
- 标签：投前管理详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【投审会】-基金立项详情/预审会、投决会
- 路径：`/meetingDetail/fundMeetingDetail?detailId=${detailId}&inveId=${inveId`
- 描述：投审会
- 标签：投前管理详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【投审会】-会议管理获取详情
- 路径：`/investMeeting/detail/?detailId=${detailId}&meetingId=${meetingId}`
- 描述：接口名：会议管理获取详情 | 函数：investMeetingdetail | API文件：src/api/ei-web/projPart.js:192 | 来源组件：src/views/projPart/projInveVoteMeeting/index.vue
- 标签：投前管理详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【投审会】-根据id获取用户基本信息
- 路径：`/getLastUserInfo`
- 描述：接口名：根据id获取用户基本信息 | 函数：getPassport | API文件：src/api/user.js:10 | 来源组件：src/views/projPart/projInveVoteMeeting/components/update.vue
- 标签：投前管理详情 / 投审会
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【投审会】-基本信息保存接口
- 路径：`/backUp/saveBaseInfo`
- 描述：接口名：基本信息保存接口 | 函数：backUpsaveBaseInfo | API文件：src/api/ei-web/projPart.js:78 | 来源组件：src/views/projPart/projInveVoteMeeting/components/update.vue
- 标签：投前管理详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【投审会】-项目预审会、投决会
- 路径：`/meetingDetail/projMeetingDetail?detailId=${detailId}&inveId=${inveId`
- 描述：投审会
- 标签：投前管理详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【投审会】-基金预审会的最新审核的数据
- 路径：`/meetingDetail/initMeetingDetail`
- 描述：接口名：基金预审会的最新审核的数据 | 函数：initMeetingDetail | API文件：src/api/ei-web/projPart.js:117 | 来源组件：src/views/projPart/projInveVoteMeeting/components/update.vue
- 标签：投前管理详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【投审会】-获取当前登录人的部门总监
- 路径：`/meetingDetail/getDeptManager`
- 描述：接口名：获取当前登录人的部门总监 | 函数：meetingDetailgetDeptManager | API文件：src/api/ei-web/projPart.js:1146 | 来源组件：src/views/projPart/projInveVoteMeeting/components/update.vue
- 标签：投前管理详情 / 投审会
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【投审会】-保存项目投决会
- 路径：`/meetingDetail/addProjDecisionMeeting`
- 描述：接口名：保存项目投决会 | 函数：meetingDetailaddProjDecisionMeeting | API文件：src/api/ei-web/projPart.js:1167 | 来源组件：src/views/projPart/projInveVoteMeeting/components/update.vue
- 标签：投前管理详情 / 投审会
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【投审会】-项目出资主体列表
- 路径：`/proj/funderList`
- 描述：接口名：项目出资主体列表 | 函数：getfundInfo | API文件：src/api/ei-web/resourcePool.js:43 | 来源组件：src/views/projPart/projInveVoteMeeting/components/update.vue
- 标签：投前管理详情 / 投审会
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【投审会】-基金投资决策结果反馈
- 路径：`/meetingDetail/resultFeedBack`
- 描述：接口名：基金投资决策结果反馈 | 函数：meetingDetailresultFeedBack | API文件：src/api/ei-web/projPart.js:237 | 来源组件：src/views/fundPlat/fundInveVoteCommittee/components/feedback.vue
- 标签：投前管理详情 / 投审会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【投审会】-获取会议管理-会议结果-会议结果录入详情
- 路径：`/result/detailInfo`
- 描述：接口名：获取会议管理-会议结果-会议结果录入详情 | 函数：resultDetail | API文件：src/api/ei-web/projPart.js:244 | 来源组件：src/views/fundPlat/fundInveVoteCommittee/components/feedback.vue
- 标签：投前管理详情 / 投审会
- 来源：`all_api_map.md`

## 党组织

### 【GET】-【投前管理详情】-【党组织】-会议公共接分页
- 路径：`/meetingDetail/allMeetingList`
- 描述：接口名：会议公共接分页 | 函数：allMeetingList | API文件：src/api/mujijin/index.js:445 | 来源组件：src/views/fundPlat/meetingCollection/index.vue、src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 党组织
- 来源：`all_api_map.md`

### 【DELETE】-【投前管理详情】-【党组织】-删除会议
- 路径：`/meetingDetail/deleteAllMeeting`
- 描述：接口名：删除会议 | 函数：deleteAllMeeting | API文件：src/api/mujijin/index.js:461 | 来源组件：src/views/fundPlat/meetingCollection/index.vue
- 标签：投前管理详情 / 党组织
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【党组织】-会议公共接口线新增
- 路径：`/meetingDetail/addAllMeeting`
- 描述：接口名：会议公共接口线新增 | 函数：addAllMeeting | API文件：src/api/mujijin/index.js:453 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 党组织
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【党组织】-会议公共接口
- 路径：`/investMeeting/meetingDetail`
- 描述：接口名：会议公共接口 | 函数：meetingDetail | API文件：src/api/mujijin/index.js:468 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 党组织
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【党组织】-基金议案列表
- 路径：`/meetingDetail/fundMeetingList`
- 描述：接口名：基金议案列表 | 函数：meetingDetailfundMeetingList | API文件：src/api/zijijin/index.js:128 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 党组织
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【党组织】-项目预审会投决会列表
- 路径：`/meetingDetail/projMeetingList`
- 描述：接口名：项目预审会投决会列表 | 函数：meetingDetailProjList | API文件：src/api/zijijin/index.js:136 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 党组织
- 来源：`all_api_map.md`

## 董事会/总经办会

### 【GET】-【投前管理详情】-【董事会/总经办会】-会议公共接分页
- 路径：`/meetingDetail/allMeetingList`
- 描述：接口名：会议公共接分页 | 函数：allMeetingList | API文件：src/api/mujijin/index.js:445 | 来源组件：src/views/fundPlat/meetingCollection/index.vue、src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 董事会/总经办会
- 来源：`all_api_map.md`

### 【DELETE】-【投前管理详情】-【董事会/总经办会】-删除会议
- 路径：`/meetingDetail/deleteAllMeeting`
- 描述：接口名：删除会议 | 函数：deleteAllMeeting | API文件：src/api/mujijin/index.js:461 | 来源组件：src/views/fundPlat/meetingCollection/index.vue
- 标签：投前管理详情 / 董事会/总经办会
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【董事会/总经办会】-会议公共接口线新增
- 路径：`/meetingDetail/addAllMeeting`
- 描述：接口名：会议公共接口线新增 | 函数：addAllMeeting | API文件：src/api/mujijin/index.js:453 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 董事会/总经办会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【董事会/总经办会】-会议公共接口
- 路径：`/investMeeting/meetingDetail`
- 描述：接口名：会议公共接口 | 函数：meetingDetail | API文件：src/api/mujijin/index.js:468 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 董事会/总经办会
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【董事会/总经办会】-基金议案列表
- 路径：`/meetingDetail/fundMeetingList`
- 描述：接口名：基金议案列表 | 函数：meetingDetailfundMeetingList | API文件：src/api/zijijin/index.js:128 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 董事会/总经办会
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【董事会/总经办会】-项目预审会投决会列表
- 路径：`/meetingDetail/projMeetingList`
- 描述：接口名：项目预审会投决会列表 | 函数：meetingDetailProjList | API文件：src/api/zijijin/index.js:136 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 董事会/总经办会
- 来源：`all_api_map.md`

## 市政府决策研究

### 【GET】-【投前管理详情】-【市政府决策研究】-会议公共接分页
- 路径：`/meetingDetail/allMeetingList`
- 描述：接口名：会议公共接分页 | 函数：allMeetingList | API文件：src/api/mujijin/index.js:445 | 来源组件：src/views/fundPlat/meetingCollection/index.vue、src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 市政府决策研究
- 来源：`all_api_map.md`

### 【DELETE】-【投前管理详情】-【市政府决策研究】-删除会议
- 路径：`/meetingDetail/deleteAllMeeting`
- 描述：接口名：删除会议 | 函数：deleteAllMeeting | API文件：src/api/mujijin/index.js:461 | 来源组件：src/views/fundPlat/meetingCollection/index.vue
- 标签：投前管理详情 / 市政府决策研究
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【市政府决策研究】-会议公共接口线新增
- 路径：`/meetingDetail/addAllMeeting`
- 描述：接口名：会议公共接口线新增 | 函数：addAllMeeting | API文件：src/api/mujijin/index.js:453 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 市政府决策研究
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【市政府决策研究】-会议公共接口
- 路径：`/investMeeting/meetingDetail`
- 描述：接口名：会议公共接口 | 函数：meetingDetail | API文件：src/api/mujijin/index.js:468 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 市政府决策研究
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【市政府决策研究】-基金议案列表
- 路径：`/meetingDetail/fundMeetingList`
- 描述：接口名：基金议案列表 | 函数：meetingDetailfundMeetingList | API文件：src/api/zijijin/index.js:128 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 市政府决策研究
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【市政府决策研究】-项目预审会投决会列表
- 路径：`/meetingDetail/projMeetingList`
- 描述：接口名：项目预审会投决会列表 | 函数：meetingDetailProjList | API文件：src/api/zijijin/index.js:136 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 市政府决策研究
- 来源：`all_api_map.md`

## 基金投决会

### 【GET】-【投前管理详情】-【基金投决会】-会议公共接分页
- 路径：`/meetingDetail/allMeetingList`
- 描述：接口名：会议公共接分页 | 函数：allMeetingList | API文件：src/api/mujijin/index.js:445 | 来源组件：src/views/fundPlat/meetingCollection/index.vue、src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 基金投决会
- 来源：`all_api_map.md`

### 【DELETE】-【投前管理详情】-【基金投决会】-删除会议
- 路径：`/meetingDetail/deleteAllMeeting`
- 描述：接口名：删除会议 | 函数：deleteAllMeeting | API文件：src/api/mujijin/index.js:461 | 来源组件：src/views/fundPlat/meetingCollection/index.vue
- 标签：投前管理详情 / 基金投决会
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【基金投决会】-会议公共接口线新增
- 路径：`/meetingDetail/addAllMeeting`
- 描述：接口名：会议公共接口线新增 | 函数：addAllMeeting | API文件：src/api/mujijin/index.js:453 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 基金投决会
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【基金投决会】-会议公共接口
- 路径：`/investMeeting/meetingDetail`
- 描述：接口名：会议公共接口 | 函数：meetingDetail | API文件：src/api/mujijin/index.js:468 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 基金投决会
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【基金投决会】-基金议案列表
- 路径：`/meetingDetail/fundMeetingList`
- 描述：接口名：基金议案列表 | 函数：meetingDetailfundMeetingList | API文件：src/api/zijijin/index.js:128 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 基金投决会
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【基金投决会】-项目预审会投决会列表
- 路径：`/meetingDetail/projMeetingList`
- 描述：接口名：项目预审会投决会列表 | 函数：meetingDetailProjList | API文件：src/api/zijijin/index.js:136 | 来源组件：src/views/fundPlat/meetingCollection/components/update.vue
- 标签：投前管理详情 / 基金投决会
- 来源：`all_api_map.md`

## 市国资委备案

### 【POST】-【投前管理详情】-【市国资委备案】-列表市国资委备案
- 路径：`/assetsRecord/list`
- 描述：接口名：列表市国资委备案 | 函数：assetsRecordList | API文件：src/api/ei-web/businessView.js:736 | 来源组件：src/views/projPart/projAssetsRecord/index.vue
- 标签：投前管理详情 / 市国资委备案
- 来源：`all_api_map.md`

### 【DELETE】-【投前管理详情】-【市国资委备案】-删除
- 路径：`/assetsRecord/delete/${id}`
- 描述：接口名：删除 | 函数：assetsRecordDelete | API文件：src/api/ei-web/businessView.js:759 | 来源组件：src/views/projPart/projAssetsRecord/index.vue
- 标签：投前管理详情 / 市国资委备案
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【市国资委备案】-获取详情
- 路径：`/assetsRecord/detail/${id}`
- 描述：接口名：获取详情 | 函数：assetsRecordDetail | API文件：src/api/ei-web/businessView.js:744 | 来源组件：src/views/projPart/projAssetsRecord/components/form.vue
- 标签：投前管理详情 / 市国资委备案
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【市国资委备案】-保存
- 路径：`/assetsRecord/save`
- 描述：接口名：保存 | 函数：assetsRecordSave | API文件：src/api/ei-web/businessView.js:751 | 来源组件：src/views/projPart/projAssetsRecord/components/form.vue
- 标签：投前管理详情 / 市国资委备案
- 来源：`all_api_map.md`

## 协议签订

### 【GET】-【投前管理详情】-【协议签订】-投资协议数据表列表
- 路径：`/contractFile/listAggree`
- 描述：接口名：投资协议数据表列表 | 函数：contractFilelistAggree | API文件：src/api/ei-web/projPart.js:823 | 来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue、src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/restockModal.vue
- 标签：投前管理详情 / 协议签订
- 来源：`all_api_map.md`

### 【DELETE】-【投前管理详情】-【协议签订】-删除投资协议数据表
- 路径：`/contractFile/deleteAggree/${id}`
- 描述：接口名：删除投资协议数据表 | 函数：contractFiledeleteAggree | API文件：src/api/ei-web/projPart.js:845 | 来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue
- 标签：投前管理详情 / 协议签订
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【协议签订】-获取项目合同文件信息详情
- 路径：`/contractFile/detail/${id}`
- 描述：接口名：获取项目合同文件信息详情 | 函数：contractFiledetail | API文件：src/api/ei-web/projPart.js:858 | 来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue、src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue
- 标签：投前管理详情 / 协议签订
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【协议签订】-项目出资主体列表
- 路径：`/proj/funderList`
- 描述：接口名：项目出资主体列表 | 函数：getfundInfo | API文件：src/api/ei-web/resourcePool.js:43 | 来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue
- 标签：投前管理详情 / 协议签订
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【协议签订】-用户列表
- 路径：`/api/user/getUserListPage`
- 描述：接口名：用户列表 | 函数：getMangerPerson | API文件：src/api/ei-web/resourcePool.js:131 | 来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/index.vue
- 标签：投前管理详情 / 协议签订
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【协议签订】-根据id获取用户基本信息
- 路径：`/getLastUserInfo`
- 描述：接口名：根据id获取用户基本信息 | 函数：getPassport | API文件：src/api/user.js:10 | 来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue、src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/updateCopy.vue
- 标签：投前管理详情 / 协议签订
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【协议签订】-获取协议编码
- 路径：`/contractFile/getCode`
- 描述：接口名：获取协议编码 | 函数：contractFilegetCode | API文件：src/api/ei-web/projPart.js:888 | 来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue
- 标签：投前管理详情 / 协议签订
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【协议签订】-新增投资协议
- 路径：`/contractFile/addAggree`
- 描述：接口名：新增投资协议 | 函数：addAggree | API文件：src/api/ei-web/projPart.js:896 | 来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue、src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/updateCopy.vue
- 标签：投前管理详情 / 协议签订
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【协议签订】-根据id获取用户基本信息
- 路径：`/getUserInformation?id=${id}`
- 描述：接口名：根据id获取用户基本信息 | 函数：getUserInformation | API文件：src/api/user.js:73 | 来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/updateCopy.vue
- 标签：投前管理详情 / 协议签订
- 来源：`all_api_map.md`

## 项目出资

### 【POST】-【投前管理详情】-【项目出资】-基金投资支付列表
- 路径：`/payment/listProj`
- 描述：接口名：基金投资支付列表 | 函数：paymentlistProj | API文件：src/api/zijijin/index.js:191 | 来源组件：src/views/projPart/Contributions/index.vue
- 标签：投前管理详情 / 项目出资
- 来源：`all_api_map.md`

### 【DELETE】-【投前管理详情】-【项目出资】-删除投资支付表（四合一）
- 路径：`/payment/delete/${id}`
- 描述：接口名：删除投资支付表（四合一） | 函数：paymentdelete | API文件：src/api/zijijin/index.js:390 | 来源组件：src/views/projPart/Contributions/index.vue
- 标签：投前管理详情 / 项目出资
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【项目出资】-基金/项目投资支付详情
- 路径：`/payment/detailFund/${id}`
- 描述：接口名：基金/项目投资支付详情 | 函数：paymentdetailFund | API文件：src/api/ei-web/projPart.js:99 | 来源组件：src/views/projPart/Contributions/index.vue、src/views/projPart/Contributions/components/update.vue、src/views/projPart/Contributions/components/updatedetail.vue
- 标签：投前管理详情 / 项目出资
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【项目出资】-新增基金详情-出资初始化数据
- 路径：`/payment/contractInitDetail`
- 描述：接口名：新增基金详情-出资初始化数据 | 函数：contractInitDetail | API文件：src/api/ei-web/projPart.js:1209 | 来源组件：src/views/projPart/Contributions/index.vue、src/views/projPart/Contributions/components/update.vue
- 标签：投前管理详情 / 项目出资
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【项目出资】-会议公共接分页
- 路径：`/meetingDetail/allMeetingList`
- 描述：接口名：会议公共接分页 | 函数：allMeetingList | API文件：src/api/mujijin/index.js:445 | 来源组件：src/views/projPart/Contributions/index.vue、src/views/projPart/Contributions/components/update.vue
- 标签：投前管理详情 / 项目出资
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【项目出资】-列表
- 路径：`/inveDetail/list`
- 描述：接口名：列表 | 函数：inveDetaillist | API文件：src/api/zijijin/index.js:242 | 来源组件：src/views/projPart/Contributions/components/update.vue、src/views/projPart/Contributions/components/updatedetail.vue
- 标签：投前管理详情 / 项目出资
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【项目出资】-根据id获取用户基本信息
- 路径：`/getLastUserInfo`
- 描述：接口名：根据id获取用户基本信息 | 函数：getPassport | API文件：src/api/user.js:10 | 来源组件：src/views/projPart/Contributions/components/update.vue、src/views/projPart/Contributions/components/updatedetail.vue、src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue、src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/updateCopy.vue
- 标签：投前管理详情 / 项目出资
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【项目出资】-投资支付新增
- 路径：`/payment/addProj`
- 描述：接口名：投资支付新增 | 函数：paymentaddProj | API文件：src/api/ei-web/projPart.js:1202 | 来源组件：src/views/projPart/Contributions/components/update.vue
- 标签：投前管理详情 / 项目出资
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【项目出资】-用户列表
- 路径：`/api/user/getUserListPage`
- 描述：接口名：用户列表 | 函数：getMangerPerson | API文件：src/api/ei-web/resourcePool.js:131 | 来源组件：src/views/projPart/Contributions/components/update.vue、src/views/projPart/Contributions/components/updatedetail.vue
- 标签：投前管理详情 / 项目出资
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【项目出资】-基金管理人列表
- 路径：`/fundMcInfoList`
- 描述：接口名：基金管理人列表 | 函数：fundMcInfoList | API文件：src/api/ei-web/McInfo.js:20 | 来源组件：src/views/projPart/Contributions/components/update.vue、src/views/projPart/Contributions/components/updatedetail.vue
- 标签：投前管理详情 / 项目出资
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【项目出资】-投资支付新增
- 路径：`/payment/addFund`
- 描述：接口名：投资支付新增 | 函数：paymentaddFund | API文件：src/api/ei-web/projPart.js:1195 | 来源组件：src/views/projPart/Contributions/components/updatedetail.vue
- 标签：投前管理详情 / 项目出资
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【项目出资】-获取项目合同文件信息详情
- 路径：`/contractFile/detail/${id}`
- 描述：接口名：获取项目合同文件信息详情 | 函数：contractFiledetail | API文件：src/api/ei-web/projPart.js:858 | 来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue
- 标签：投前管理详情 / 项目出资
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【项目出资】-获取协议编码
- 路径：`/contractFile/getCode`
- 描述：接口名：获取协议编码 | 函数：contractFilegetCode | API文件：src/api/ei-web/projPart.js:888 | 来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue
- 标签：投前管理详情 / 项目出资
- 来源：`all_api_map.md`

### 【POST】-【投前管理详情】-【项目出资】-新增投资协议
- 路径：`/contractFile/addAggree`
- 描述：接口名：新增投资协议 | 函数：addAggree | API文件：src/api/ei-web/projPart.js:896 | 来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/update.vue、src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/updateCopy.vue
- 标签：投前管理详情 / 项目出资
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【项目出资】-投资协议数据表列表
- 路径：`/contractFile/listAggree`
- 描述：接口名：投资协议数据表列表 | 函数：contractFilelistAggree | API文件：src/api/ei-web/projPart.js:823 | 来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/restockModal.vue
- 标签：投前管理详情 / 项目出资
- 来源：`all_api_map.md`

### 【GET】-【投前管理详情】-【项目出资】-根据id获取用户基本信息
- 路径：`/getUserInformation?id=${id}`
- 描述：接口名：根据id获取用户基本信息 | 函数：getUserInformation | API文件：src/api/user.js:73 | 来源组件：src/views/fundPlat/tzzjjDetail/components/investmentAgreement/components/updateCopy.vue
- 标签：投前管理详情 / 项目出资
- 来源：`all_api_map.md`
- 

## 投后管理基本信息

### 【POST】-【投后管理详情】-【基本信息】-项目出资主体列表
- 路径：`/proj/funderList`
- 描述：接口名：项目出资主体列表 | 函数：getfundInfo | API文件：src/api/ei-web/resourcePool.js:43 | 来源组件：src/views/businessView/detail/base-detail.vue
- 标签：投后管理详情 / 基本信息
- 来源：`all_api_map.md`

### 【GET】-【投后管理详情】-【基本信息】-用户列表
- 路径：`/api/user/getUserListPage`
- 描述：接口名：用户列表 | 函数：getMangerPerson | API文件：src/api/ei-web/resourcePool.js:131 | 来源组件：src/views/businessView/detail/base-detail.vue
- 标签：投后管理详情 / 基本信息
- 来源：`all_api_map.md`

## 项目列表

### 【POST】-【投后管理详情】-【项目列表】-投前项目列表
- 路径：`/back/preProjList`
- 描述：接口名：投前项目列表 | 函数：preProjList | API文件：src/api/project/index.js:11 | 来源组件：src/views/businessView/projList/index.vue
- 标签：投后管理详情 / 项目列表
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【项目列表】-项目列表
- 路径：`/proj/list`
- 描述：接口名：项目列表 | 函数：projList | API文件：src/api/project/index.js:4 | 来源组件：src/views/businessView/businessInfo/index.vue
- 标签：投后管理详情 / 项目列表
- 来源：`all_api_map.md`

### 【GET】-【投后管理详情】-【项目列表】-投后出资主体列表
- 路径：`/afterFunder/contributor?enterpriseId=${enterpriseId}&projId=${projId}`
- 描述：接口名：投后出资主体列表 | 函数：afterFunderContributor | API文件：src/api/project/index.js:89 | 来源组件：src/views/businessView/businessInfo/index.vue
- 标签：投后管理详情 / 项目列表
- 来源：`all_api_map.md`

### 【DELETE】-【投后管理详情】-【项目列表】-删除项目信息
- 路径：`/proj/delete/${params.id}`
- 描述：接口名：删除项目信息 | 函数：projDel | API文件：src/api/project/index.js:110 | 来源组件：src/views/projPart/projList/card/index.vue、src/views/businessView/businessInfo/card/card.vue
- 标签：投后管理详情 / 项目列表
- 来源：`all_api_map.md`

### 【PUT】-【投后管理详情】-【项目列表】-更新项目状态
- 路径：`/proj/updateProjStatus`
- 描述：接口名：更新项目状态 | 函数：updateProjStatus | API文件：src/api/project/index.js:239 | 来源组件：src/views/projPart/projList/card/index.vue
- 标签：投后管理详情 / 项目列表
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【项目列表】-保存基金注销详细信息
- 路径：`/projStop/save`
- 描述：接口名：保存基金注销详细信息 | 函数：saveStop | API文件：src/api/project/index.js:247 | 来源组件：src/views/projPart/projList/card/index.vue
- 标签：投后管理详情 / 项目列表
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【项目列表】-暂缓恢复
- 路径：`/projStop/recover`
- 描述：接口名：暂缓恢复 | 函数：recoverStop | API文件：src/api/project/index.js:255 | 来源组件：src/views/projPart/projList/card/index.vue
- 标签：投后管理详情 / 项目列表
- 来源：`all_api_map.md`

## 项目走访

### 【POST】-【投后管理详情】-【项目走访】-基金走访
- 路径：`/track/list`
- 描述：接口名：基金走访 | 函数：trackList | API文件：src/api/mujijin/index.js:324 | 来源组件：src/views/businessView/projVisit/index.vue
- 标签：投后管理详情 / 项目走访
- 来源：`all_api_map.md`

### 【DELETE】-【投后管理详情】-【项目走访】-删除基金走访/项目跟踪接口
- 路径：`/track/delete`
- 描述：接口名：删除基金走访/项目跟踪接口 | 函数：trackDel | API文件：src/api/mujijin/index.js:368 | 来源组件：src/views/businessView/projVisit/index.vue
- 标签：投后管理详情 / 项目走访
- 来源：`all_api_map.md`

### 【GET】-【投后管理详情】-【项目走访】-根据id获取用户基本信息
- 路径：`/getLastUserInfo`
- 描述：接口名：根据id获取用户基本信息 | 函数：getPassport | API文件：src/api/user.js:10 | 来源组件：src/views/businessView/projVisit/components/update.vue
- 标签：投后管理详情 / 项目走访
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【项目走访】-新增基金走访/项目跟踪、资源池走访
- 路径：`/track/add`
- 描述：接口名：新增基金走访/项目跟踪、资源池走访 | 函数：trackAdd | API文件：src/api/mujijin/index.js:341 | 来源组件：src/views/businessView/projVisit/components/update.vue
- 标签：投后管理详情 / 项目走访
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【项目走访】-修改基金走访/项目跟踪接口
- 路径：`/track/update`
- 描述：接口名：修改基金走访/项目跟踪接口 | 函数：trackUpdate | API文件：src/api/mujijin/index.js:350 | 来源组件：src/views/businessView/projVisit/components/update.vue
- 标签：投后管理详情 / 项目走访
- 来源：`all_api_map.md`

### 【GET】-【投后管理详情】-【项目走访】-获取基金走访/项目跟踪接口详情
- 路径：`/track/detail`
- 描述：接口名：获取基金走访/项目跟踪接口详情 | 函数：trackDetail | API文件：src/api/mujijin/index.js:359 | 来源组件：src/views/businessView/projVisit/components/update.vue
- 标签：投后管理详情 / 项目走访
- 来源：`all_api_map.md`

## 财务情况

### 【GET】-【投后管理详情】-【财务情况】-财务删除
- 路径：`/enteMFina/deleteEnteMFinaInfo?pkId=${pkId}`
- 描述：接口名：财务删除 | 函数：deleteEnteMFinaInfoNew | API文件：src/api/ei-web/businessView.js:683 | 来源组件：src/views/businessView/financeInfo/index.vue
- 标签：投后管理详情 / 财务情况
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【财务情况】-财务列表
- 路径：`/enteMFina/enteMFinaInfoList`
- 描述：接口名：财务列表 | 函数：enteMFinaInfoListNew | API文件：src/api/ei-web/businessView.js:698 | 来源组件：src/views/businessView/financeInfo/index.vue
- 标签：投后管理详情 / 财务情况
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【财务情况】-财务新增
- 路径：`/enteMFina/addEnteMFinaInfo`
- 描述：接口名：财务新增 | 函数：addEnteMFinaInfoNew | API文件：src/api/ei-web/businessView.js:660 | 来源组件：src/views/businessView/financeInfo/components/formPage.vue
- 标签：投后管理详情 / 财务情况
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【财务情况】-财务更新
- 路径：`/enteMFina/updateEnteMFinaInfo`
- 描述：接口名：财务更新 | 函数：updateEnteMFinaInfoNew | API文件：src/api/ei-web/businessView.js:668 | 来源组件：src/views/businessView/financeInfo/components/formPage.vue
- 标签：投后管理详情 / 财务情况
- 来源：`all_api_map.md`

### 【GET】-【投后管理详情】-【财务情况】-财务详情
- 路径：`/enteMFina/fundEnteMFinaInfo/detail/${pkId}`
- 描述：接口名：财务详情 | 函数：fundEnteMFinaInfoDetailNew | API文件：src/api/ei-web/businessView.js:676 | 来源组件：src/views/businessView/financeInfo/components/formPage.vue
- 标签：投后管理详情 / 财务情况
- 来源：`all_api_map.md`

## 项目进展

### 【GET】-【投后管理详情】-【项目进展】-任务执行情况列表
- 路径：`/projectdebriefing/list`
- 描述：接口名：任务执行情况列表 | 函数：projProcessList | API文件：src/api/ei-web/projPart.js:1835 | 来源组件：src/views/businessView/projProcess/personS.vue
- 标签：投后管理详情 / 项目进展
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【项目进展】-新增
- 路径：`/projectdebriefing/add`
- 描述：接口名：新增 | 函数：projProcessAdd | API文件：src/api/ei-web/projPart.js:1844 | 来源组件：src/views/businessView/projProcess/personS.vue
- 标签：投后管理详情 / 项目进展
- 来源：`all_api_map.md`

### 【DELETE】-【投后管理详情】-【项目进展】-删除
- 路径：`/projectdebriefing/delete/${id}`
- 描述：接口名：删除 | 函数：projProcessDel | API文件：src/api/ei-web/projPart.js:1860 | 来源组件：src/views/businessView/projProcess/personS.vue
- 标签：投后管理详情 / 项目进展
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【项目进展】-项目进展列表
- 路径：`/projectProgress/list`
- 描述：接口名：项目进展列表 | 函数：projectProgressList | API文件：src/api/ei-web/businessView.js:44 | 来源组件：src/views/businessView/activitiesProgress/components/listView.vue
- 标签：投后管理详情 / 项目进展
- 来源：`all_api_map.md`

## 后续融资情况

### 【POST】-【投后管理详情】-【后续融资情况】-获取后续融资列表
- 路径：`/followupFinancing/followupFinancingList`
- 描述：接口名：获取后续融资列表 | 函数：followupFinancingfollowupFinancingList | API文件：src/api/zijijin/index.js:284 | 来源组件：src/views/businessView/Subsequentfinancing/index.vue
- 标签：投后管理详情 / 后续融资情况
- 来源：`all_api_map.md`

### 【GET】-【投后管理详情】-【后续融资情况】-删除信息
- 路径：`/followupFinancing/delete?financingId=${id}`
- 描述：接口名：删除信息 | 函数：followupFinancingdelete | API文件：src/api/zijijin/index.js:444 | 来源组件：src/views/businessView/Subsequentfinancing/index.vue
- 标签：投后管理详情 / 后续融资情况
- 来源：`all_api_map.md`

### 【GET】-【投后管理详情】-【后续融资情况】-投后出资主体列表
- 路径：`/afterFunder/contributor?enterpriseId=${enterpriseId}&projId=${projId}`
- 描述：接口名：投后出资主体列表 | 函数：afterFunderContributor | API文件：src/api/project/index.js:89 | 来源组件：src/views/businessView/Subsequentfinancing/index.vue
- 标签：投后管理详情 / 后续融资情况
- 来源：`all_api_map.md`

### 【GET】-【投后管理详情】-【后续融资情况】-详细信息
- 路径：`/followupFinancing/detail/${id}`
- 描述：接口名：详细信息 | 函数：followupFinancingdetail | API文件：src/api/ei-web/projPart.js:1302 | 来源组件：src/views/businessView/Subsequentfinancing/components/update.vue、src/views/businessView/Subsequentfinancing/components/updatedetail.vue
- 标签：投后管理详情 / 后续融资情况
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【后续融资情况】-保存后续融资
- 路径：`/followupFinancing/save`
- 描述：接口名：保存后续融资 | 函数：followupFinancingsave | API文件：src/api/ei-web/projPart.js:1352 | 来源组件：src/views/businessView/Subsequentfinancing/components/update.vue、src/views/businessView/Subsequentfinancing/components/updatedetail.vue
- 标签：投后管理详情 / 后续融资情况
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【后续融资情况】-项目出资主体列表
- 路径：`/proj/funderList`
- 描述：接口名：项目出资主体列表 | 函数：projfunderList | API文件：src/api/mujijin/index.js:63 | 来源组件：src/views/businessView/Subsequentfinancing/components/update.vue
- 标签：投后管理详情 / 后续融资情况
- 来源：`all_api_map.md`

## 我方定期估值

### 【GET】-【投后管理详情】-【我方定期估值】-投后列表
- 路径：`/projValuation/objectValuationList`
- 描述：接口名：投后列表 | 函数：objectValuationPage | API文件：src/api/ei-web/externalProj.js:132 | 来源组件：src/views/businessView/valuation/valuationPage.vue
- 标签：投后管理详情 / 我方定期估值
- 来源：`all_api_map.md`

### 【DELETE】-【投后管理详情】-【我方定期估值】-定期估值删除
- 路径：`/projValuation/delete/${id}`
- 描述：接口名：定期估值删除 | 函数：projValuationDel | API文件：src/api/ei-web/externalProj.js:140 | 来源组件：src/views/businessView/valuation/valuationPage.vue
- 标签：投后管理详情 / 我方定期估值
- 来源：`all_api_map.md`

### 【GET】-【投后管理详情】-【我方定期估值】-内部项目回收款详情
- 路径：`/projValuation/projReceiptQuit/getAfterInitInfo`
- 描述：接口名：内部项目回收款详情 | 函数：getAfterInitInfo | API文件：src/api/ei-web/externalProj.js:154 | 来源组件：src/views/businessView/valuation/components/formPage.vue
- 标签：投后管理详情 / 我方定期估值
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【我方定期估值】-新增项目估值接口
- 路径：`/projValuation/add`
- 描述：接口名：新增项目估值接口 | 函数：projValuationAdd | API文件：src/api/ei-web/externalProj.js:161 | 来源组件：src/views/businessView/valuation/components/formPage.vue
- 标签：投后管理详情 / 我方定期估值
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【我方定期估值】-修改
- 路径：`/projValuation/update/${pkId}`
- 描述：接口名：修改 | 函数：projValuationUpdate | API文件：src/api/ei-web/externalProj.js:168 | 来源组件：src/views/businessView/valuation/components/formPage.vue
- 标签：投后管理详情 / 我方定期估值
- 来源：`all_api_map.md`

### 【GET】-【投后管理详情】-【我方定期估值】-详情
- 路径：`/projValuation/detainfo/${pkId}`
- 描述：接口名：详情 | 函数：projValuationDetail | API文件：src/api/ei-web/externalProj.js:175 | 来源组件：src/views/businessView/valuation/components/formPage.vue
- 标签：投后管理详情 / 我方定期估值
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【我方定期估值】-获取后续融资列表
- 路径：`/followupFinancing/followupFinancingList`
- 描述：接口名：获取后续融资列表 | 函数：followupFinancingfollowupFinancingList | API文件：src/api/zijijin/index.js:284 | 来源组件：src/views/businessView/valuation/components/formPage.vue
- 标签：投后管理详情 / 我方定期估值
- 来源：`all_api_map.md`

## 定期报告

### 【GET】-【投后管理详情】-【定期报告】-定期分析报告分页
- 路径：`/epValueRpt/list`
- 描述：接口名：定期分析报告分页 | 函数：epValuRptList | API文件：src/api/ei-web/externalProj.js:181 | 来源组件：src/views/businessView/report/reportPage.vue
- 标签：投后管理详情 / 定期报告
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【定期报告】-保存定期分析报告
- 路径：`/epValueRpt/add`
- 描述：接口名：保存定期分析报告 | 函数：saveEpValuRptInfo | API文件：src/api/ei-web/externalProj.js:188 | 来源组件：src/views/businessView/report/reportPage.vue
- 标签：投后管理详情 / 定期报告
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【定期报告】-删除定期分析报告
- 路径：`/epValueRpt/delete/${id}`
- 描述：接口名：删除定期分析报告 | 函数：deleteEpValuRpt | API文件：src/api/ei-web/externalProj.js:195 | 来源组件：src/views/businessView/report/reportPage.vue
- 标签：投后管理详情 / 定期报告
- 来源：`all_api_map.md`

## 基金分配

### 【POST】-【投后管理详情】-【基金分配】-基金分配列表
- 路径：`/accountDetail/list`
- 描述：接口名：基金分配列表 | 函数：accountDetaillist | API文件：src/api/zijijin/index.js:219 | 来源组件：src/views/businessView/fundallocation/index.vue
- 标签：投后管理详情 / 基金分配
- 来源：`all_api_map.md`

### 【GET】-【投后管理详情】-【基金分配】-详情
- 路径：`/accountDetail/afterTotalDetail`
- 描述：接口名：详情 | 函数：afterTotalDetail | API文件：src/api/zijijin/index.js:234 | 来源组件：src/views/businessView/fundallocation/index.vue
- 标签：投后管理详情 / 基金分配
- 来源：`all_api_map.md`

### 【GET】-【投后管理详情】-【基金分配】-删除
- 路径：`/accountDetail/delete?pkId=${id}`
- 描述：接口名：删除 | 函数：accountDetailDel | API文件：src/api/zijijin/index.js:420 | 来源组件：src/views/businessView/fundallocation/index.vue
- 标签：投后管理详情 / 基金分配
- 来源：`all_api_map.md`

### 【GET】-【投后管理详情】-【基金分配】-获取基金分配详情
- 路径：`/allocation/detailAllocation/${id}`
- 描述：接口名：获取基金分配详情 | 函数：allocationdetailAllocation | API文件：src/api/ei-web/projPart.js:1308 | 来源组件：src/views/businessView/fundallocation/index.vue
- 标签：投后管理详情 / 基金分配
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【基金分配】-投前项目列表
- 路径：`/back/preProjList`
- 描述：接口名：投前项目列表 | 函数：preProjList | API文件：src/api/project/index.js:11 | 来源组件：src/views/businessView/fundallocation/index.vue、src/views/businessView/fundallocation/components/update.vue
- 标签：投后管理详情 / 基金分配
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【基金分配】-列表
- 路径：`/inveDetail/list`
- 描述：接口名：列表 | 函数：inveDetaillist | API文件：src/api/zijijin/index.js:242 | 来源组件：src/views/businessView/fundallocation/components/update.vue、src/views/businessView/fundallocation/components/updatedetail.vue
- 标签：投后管理详情 / 基金分配
- 来源：`all_api_map.md`

### 【GET】-【投后管理详情】-【基金分配】-根据id获取用户基本信息
- 路径：`/getLastUserInfo`
- 描述：接口名：根据id获取用户基本信息 | 函数：getPassport | API文件：src/api/user.js:10 | 来源组件：src/views/businessView/fundallocation/components/update.vue、src/views/businessView/fundallocation/components/updatedetail.vue
- 标签：投后管理详情 / 基金分配
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【基金分配】-新增
- 路径：`/accountDetail/add`
- 描述：接口名：新增 | 函数：accountDetailAdd | API文件：src/api/ei-web/projPart.js:1239 | 来源组件：src/views/businessView/fundallocation/components/update.vue
- 标签：投后管理详情 / 基金分配
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【基金分配】-编辑
- 路径：`/accountDetail/update`
- 描述：接口名：编辑 | 函数：accountDetailUpdate | API文件：src/api/ei-web/projPart.js:1246 | 来源组件：src/views/businessView/fundallocation/components/update.vue
- 标签：投后管理详情 / 基金分配
- 来源：`all_api_map.md`

### 【GET】-【投后管理详情】-【基金分配】-详情
- 路径：`/accountDetail/detail?pkId=${id}`
- 描述：接口名：详情 | 函数：accountDetail | API文件：src/api/ei-web/projPart.js:1314 | 来源组件：src/views/businessView/fundallocation/components/update.vue、src/views/businessView/fundallocation/components/updatedetail.vue
- 标签：投后管理详情 / 基金分配
- 来源：`all_api_map.md`

### 【POST】-【投后管理详情】-【基金分配】-新增基金分配
- 路径：`/allocation/addAllocation`
- 描述：接口名：新增基金分配 | 函数：allocationaddAllocation | API文件：src/api/ei-web/projPart.js:1232 | 来源组件：src/views/businessView/fundallocation/components/updatedetail.vue
- 标签：投后管理详情 / 基金分配
- 来源：`all_api_map.md`