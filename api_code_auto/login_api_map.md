# 登录（登录页面接口清单）

## 说明
- 登录页入口在当前 ei-view 中主要由 src/store/modules/user.js 和 src/permission.js 承接，实际登录页会跳转到 /uim-view/#/login。
- 登录/UIM 认证端点在当前 HZZB 后端源码中没有对应 controller 时，使用前端 API 函数和注释维护固定接口名；能匹配到后端 @ApiOperation(value) 的端点仍优先使用后端接口名。
- 动态权限接口 getAction(url) 按登录初始化中真实使用的 /service/getUserFuncPerm 归入登录模块。

## 入口文件
- `src/api/user.js`
- `src/store/modules/user.js`
- `src/permission.js`
- `src/api/ei-web/common.js`

## 模块接口

### 登录
- 组件文件：`src/api/user.js`, `src/store/modules/user.js`, `src/permission.js`, `src/api/ei-web/common.js`
- `POST /rsa` | 接口名：`获取公钥` | 函数：`getRsa` | API文件：`src/api/user.js:65` | 来源组件：`src/api/user.js`
- `POST /user/login` | 接口名：`用户登录` | 函数：`login` | API文件：`src/api/user.js:3` | 来源组件：`src/store/modules/user.js`
- `POST /doLoginOA` | 接口名：`OA单点登录` | 函数：`checkLoginOa` | API文件：`src/api/user.js:89` | 来源组件：`src/permission.js`
- `GET /oapush/getLinkById` | 接口名：`获取OA推送链接` | 函数：`getLinkById` | API文件：`src/api/user.js:97` | 来源组件：`src/permission.js`
- `GET /getLastUserInfo` | 接口名：`获取当前登录用户信息` | 函数：`getPassport` | API文件：`src/api/user.js:10` | 来源组件：`src/store/modules/user.js`
- `GET /attach/getFileUrlById` | 接口名：`获取头像文件地址` | 函数：`getFileUrlById` | API文件：`src/api/user.js:18` | 来源组件：`src/store/modules/user.js`
- `GET /service/getUserFuncPerm` | 接口名：`获取用户功能权限` | 函数：`getAction` | API文件：`src/api/user.js:25` | 来源组件：`src/store/modules/user.js`
- `GET /proj/getUserButtonPermissions` | 接口名：`登录后获取用户按钮功能权限` | 函数：`getUserButtonPermissions` | API文件：`src/api/ei-web/common.js:154` | 来源组件：`src/store/modules/user.js`
- `POST /process/configuration` | 接口名：`流程开启配置` | 函数：`getBtns` | API文件：`src/api/ei-web/common.js:172` | 来源组件：`src/store/modules/user.js`
- `POST /user/logout` | 接口名：`用户退出登录` | 函数：`logout` | API文件：`src/api/user.js:57` | 来源组件：`src/store/modules/user.js`
