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
- `DELETE /proj/deletePool/{param}` | 接口名：`删除资源池` | 函数：`deleteProject` | API文件：`src/api/ei-web/resourcePool.js:19` | 来源组件：`src/views/ResourcePool/components/ProjectList.vue`
- `GET /proj/companyInfo/{param}` | 接口名：`获取入库申请企业信息` | 函数：`getStockInfo` | API文件：`src/api/ei-web/resourcePool.js:26` | 来源组件：`src/views/ResourcePool/components/ProjectList.vue`
- `POST /proj/applyList` | 接口名：`资源池申请列表` | 函数：`getResourceList` | API文件：`src/api/ei-web/resourcePool.js:122` | 来源组件：`src/views/ResourcePool/components/ProjectList.vue`
- `POST /back/resourceList` | 接口名：`资源池列表` | 函数：`BackListData` | API文件：`src/api/ei-web/resourcePool.js:148` | 来源组件：`src/views/ResourcePool/components/ProjectList.vue`
- `DELETE /back/deletePool/{param}` | 接口名：`资源池删除` | 函数：`deletePool` | API文件：`src/api/ei-web/resourcePool.js:162` | 来源组件：`src/views/ResourcePool/components/ProjectList.vue`
- `POST /back/addPoolApply` | 接口名：`资源池入库申请` | 函数：`addPoolApply` | API文件：`src/api/ei-web/resourcePool.js:182` | 来源组件：`src/views/ResourcePool/components/ProjectList.vue`
- `POST /back/innovateFund` | 接口名：`项目出资主体列表` | 函数：`innovateFund` | API文件：`src/api/ei-web/resourcePool.js:168` | 来源组件：`src/views/ResourcePool/components/FormPage.vue`
- `POST /proj/notInHZList` | 接口名：`不属于杭州市内的项目` | 函数：`notInHZList` | API文件：`src/api/ei-web/externalProj.js:10` | 来源组件：`src/views/ResourcePool/components/FormPage.vue`
- `GET /projDecision/sumInvestAmount` | 接口名：`累计已投金额` | 函数：`sumInvestAmount` | API文件：`src/api/ei-web/externalProj.js:77` | 来源组件：`src/views/ResourcePool/components/FormPage.vue`
- `POST /proj/funderList` | 接口名：`项目出资主体列表` | 函数：`getfundInfo` | API文件：`src/api/ei-web/resourcePool.js:43` | 来源组件：`src/views/ResourcePool/components/ProjectStock.vue`、`src/views/ResourcePool/components/detail.vue`
- `GET /commtGics/selectGicsListInfo` | 接口名：`获取所属行业` | 函数：`getIndustryInfo` | API文件：`src/api/ei-web/resourcePool.js:58` | 来源组件：`src/views/ResourcePool/components/detail.vue`
- `DELETE /track/delete` | 接口名：`删除基金走访/项目跟踪接口` | 函数：`trackDel` | API文件：`src/api/mujijin/index.js:368` | 来源组件：`src/views/ResourcePool/components/trackRecord/trackForm.vue`、`src/views/ResourcePool/components/trackRecord/list.vue`
- `POST /track/synergyProjList` | 接口名：`项目跟踪` | 函数：`trackProjList` | API文件：`src/api/mujijin/index.js:332` | 来源组件：`src/views/ResourcePool/components/trackRecord/list.vue`
- `GET /proj/detail/{param}` | 接口名：`获取项目详情` | 函数：`projInfoDetail` | API文件：`src/api/project/index.js:62` | 来源组件：`src/views/ResourcePool/components/processDialog.vue`
- `POST /track/add` | 接口名：`新增基金走访/项目跟踪、资源池走访` | 函数：`trackAdd` | API文件：`src/api/mujijin/index.js:341` | 来源组件：`src/views/ResourcePool/components/trackRecord/components/update.vue`
- `POST /track/update` | 接口名：`修改基金走访/项目跟踪接口` | 函数：`trackUpdate` | API文件：`src/api/mujijin/index.js:350` | 来源组件：`src/views/ResourcePool/components/trackRecord/components/update.vue`
- `GET /track/detail` | 接口名：`获取基金走访/项目跟踪接口详情` | 函数：`trackDetail` | API文件：`src/api/mujijin/index.js:359` | 来源组件：`src/views/ResourcePool/components/trackRecord/components/update.vue`
- `GET /projectPC/getInveIds` | 接口名：`根据管理平台，get出资主体` | 函数：`getInveIds` | API文件：`src/api/ei-web/common.js:68` | 来源组件：`src/api/ei-web/common.js`
