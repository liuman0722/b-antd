# B 端设计规范详细文档

## 一、筛选区（Query/Filter Area）详细规范

### 1.1 布局结构

```
┌────────────────────────────────────────────────────────────────────────────┐
│ 筛选区 (Query Area)                                                         │
├────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  [标签1 ▸]:  输入框1    [标签2 ▸]:  输入框2    [标签3 ▸]:  输入框3    [标签4 ▸]:  输入框4  │
│                                                                             │
│  [标签5 ▸]:  日期范围选择器(占2格)           [标签6 ▸]:  下拉选择     [查询] [重置]      │
│                                                                             │
└────────────────────────────────────────────────────────────────────────────┘

▸ 表示标签右对齐
```

### 1.2 列数规则

| 组件类型 | 占用列数 | 每行最大列数 |
|---------|---------|-------------|
| Input、Select、单日期 | 1 列 | 4 列/行 |
| RangePicker、级联选择 | 2 列 | 3 列/行（实际 2+1） |
| 复杂自定义组件 | 按实际宽度 | 灵活调整 |

### 1.3 标签样式

```typescript
// 标签必须右对齐
const formItemLayout = {
  labelCol: { flex: '0 0 100px' },
  wrapperCol: { flex: 1 },
  labelAlign: 'right' as const,
};
```

### 1.4 按钮逻辑

```typescript
// 重置按钮显示逻辑
const showResetButton = filterFields.length > 3;

// 按钮渲染
<Space>
  <Button type="primary" onClick={handleSearch}>查询</Button>
  {showResetButton && (
    <Button onClick={handleReset}>重置</Button>
  )}
</Space>
```

### 1.5 完整示例

```tsx
import { Form, Input, Select, DatePicker, Button, Space } from 'antd';

interface FilterProps {
  onSearch: (values: FilterValues) => void;
  onReset: () => void;
}

export const OrderFilter: React.FC<FilterProps> = ({ onSearch, onReset }) => {
  const [form] = Form.useForm();
  
  const filterFields = [
    { name: 'orderNo', label: '订单号', component: <Input placeholder="请输入" /> },
    { name: 'storeName', label: '门店名称', component: <Input placeholder="请输入" /> },
    { name: 'status', label: '状态', component: <Select placeholder="请选择" options={statusOptions} /> },
    { name: 'dateRange', label: '创建时间', component: <DatePicker.RangePicker />, span: 2 },
  ];
  
  const showResetButton = filterFields.length > 3;

  return (
    <Form
      form={form}
      layout="inline"
      labelAlign="right"
      onFinish={onSearch}
    >
      <Row gutter={[16, 16]} style={{ width: '100%' }}>
        {filterFields.map((field) => (
          <Col span={field.span === 2 ? 12 : 6} key={field.name}>
            <Form.Item
              name={field.name}
              label={field.label}
              labelCol={{ flex: '0 0 80px' }}
            >
              {field.component}
            </Form.Item>
          </Col>
        ))}
        <Col span={6} style={{ textAlign: 'right' }}>
          <Space>
            <Button type="primary" htmlType="submit">查询</Button>
            {showResetButton && (
              <Button onClick={() => { form.resetFields(); onReset(); }}>重置</Button>
            )}
          </Space>
        </Col>
      </Row>
    </Form>
  );
};
```

---

## 二、表格区（Table Area）详细规范

### 2.1 列对齐规则

| 数据类型 | 对齐方式 | 示例 |
|---------|---------|------|
| 文本 | 左对齐 | 订单号、门店名 |
| 数字 | 右对齐 | 金额、数量 |
| 状态标签 | 居中 | 待处理、已完成 |
| 操作按钮 | 居中或右对齐 | 查看、编辑、删除 |

### 2.2 分页配置

```typescript
const pagination = {
  showSizeChanger: true,
  showQuickJumper: true,
  showTotal: (total: number) => `共 ${total} 条`,
  pageSizeOptions: ['10', '20', '50', '100'],
  defaultPageSize: 10,
};
```

### 2.3 操作列规范

```tsx
// 操作列顺序：查看 → 编辑 → 删除（危险操作放最后）
{
  title: '操作',
  key: 'action',
  width: 180,
  render: (_, record) => (
    <Space size="middle">
      <a onClick={() => handleView(record)}>查看</a>
      <a onClick={() => handleEdit(record)}>编辑</a>
      <Popconfirm title="确定删除？" onConfirm={() => handleDelete(record)}>
        <a style={{ color: '#ff4d4f' }}>删除</a>
      </Popconfirm>
    </Space>
  ),
}
```

### 2.4 金额格式化

```typescript
// 金额统一保留 2 位小数，千分位分隔
const formatMoney = (value: number) => {
  return `¥${value.toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ',')}`;
};

// 列定义
{
  title: '金额',
  dataIndex: 'amount',
  align: 'right',
  render: (val) => formatMoney(val),
}
```

### 2.5 状态标签颜色

```typescript
const statusColorMap: Record<string, string> = {
  pending: 'orange',    // 待处理
  processing: 'blue',   // 处理中
  success: 'green',     // 成功
  failed: 'red',        // 失败
  cancelled: 'default', // 已取消
};

// 使用 Tag 组件
<Tag color={statusColorMap[status]}>{statusText}</Tag>
```

---

## 三、弹窗（Modal）详细规范

### 3.1 结构

```
┌─────────────────────────────────────────┐
│ 标题                              [×]   │  ← Header
├─────────────────────────────────────────┤
│                                         │
│  表单内容 / 详情内容                      │  ← Content
│                                         │
├─────────────────────────────────────────┤
│                      [取消]  [确定]      │  ← Footer
└─────────────────────────────────────────┘
```

### 3.2 宽度规范

| 内容类型 | 推荐宽度 |
|---------|---------|
| 简单表单（3-5 个字段） | 520px |
| 复杂表单（6+ 个字段） | 720px |
| 详情展示 | 800px |
| 确认框 | 416px（Modal.confirm 默认） |

### 3.3 按钮顺序

```tsx
// Footer 按钮：取消在左（或隐藏），确定/提交在右
<Modal
  title="新建订单"
  open={open}
  onCancel={handleCancel}
  footer={[
    <Button key="cancel" onClick={handleCancel}>取消</Button>,
    <Button key="submit" type="primary" loading={loading} onClick={handleSubmit}>
      提交
    </Button>,
  ]}
>
  {/* content */}
</Modal>
```

---

## 四、全局导航（Menu）详细规范

### 4.1 样式要求

> **重要**：必须使用 Ant Design **白色背景**主题，禁止使用深色背景！

### 4.2 导航框架选择

#### 框架一：左侧导航菜单（默认方案）

```
┌─────────────────────────────────────────────────────────────────────────┐
│ [Logo+平台名称]                    [企业切换▼]    [消息] [用户头像▼]     │
├────────────────┬────────────────────────────────────────────────────────┤
│                │                                                        │
│  ◇ 一级菜单展开 │    页面内容区                                          │
│    ├ 二级菜单选中│                                                        │
│    ├ 二级菜单未选│                                                        │
│    └ 二级菜单未选│                                                        │
│                │                                                        │
│  ◇ 一级菜单收起 │                                                        │
│                │                                                        │
└────────────────┴────────────────────────────────────────────────────────┘
```

**特点**：
- 仅左侧导航菜单，**可嵌套三级**
- 无水平导航菜单
- **可折叠收起**

**适用场景**：
- 导航层级 **≤ 3 级**
- 相对简单的产品
- 操作切换频率高
- 有导航收纳需求

**优点**：
- 结构相对简单更清晰
- 易于向下扩展
- 各层导航可动态展示
- 视觉结构统一

#### 框架二：顶部+左侧导航菜单

```
┌─────────────────────────────────────────────────────────────────────────┐
│ [Logo]  商家  报表  营销  ...     [企业切换▼]    [消息] [用户头像▼]       │
├────────────────┬────────────────────────────────────────────────────────┤
│                │                                                        │
│  ◇ 二级菜单展开 │    页面内容区                                          │
│    ├ 三级菜单   │                                                        │
│    ├ 三级菜单   │                                                        │
│    └ ...       │                                                        │
│                │                                                        │
└────────────────┴────────────────────────────────────────────────────────┘
```

**特点**：
- 顶部一级导航 + 左侧二级多级导航
- hover 顶部一级会下拉菜单

**适用场景**：
- 大型复杂/需高拓展性的业务
- 菜单层级**超过 4 级**的复杂产品

### 4.3 Header 组件元素

```
┌─────────────────────────────────────────────────────────────────────────┐
│ ①              ②                                    ③      ④          │
│ [Logo+平台名称] [企业切换▼]                          [消息] [用户头像▼]  │
└─────────────────────────────────────────────────────────────────────────┘
```

| 序号 | 元素 | 必填 | 说明 |
|-----|------|-----|------|
| ① | Logo + 平台名称 | ✅ 必填 | 点击 Logo 可跳转至首页 |
| ② | 企业切换器 | ✅ 必填 | 触摸等同登录企业列表，支持展示不同效果（至少一个信息） |
| ③ | 消息中心 | 选填 | 消息通知入口 |
| ④ | 用户账户 | ✅ 必填 | 最多显示 **10 个字符**，超出显示省略号 |

### 4.4 菜单状态

| 状态 | 说明 |
|-----|------|
| 展开 | 一级菜单展开显示子菜单 |
| 收起 | 一级菜单收起，只显示图标 |
| 选中 | 当前激活的菜单项，高亮显示 |
| 未选中 | 非激活菜单项，默认样式 |

### 4.5 代码示例

```tsx
import { Layout, Menu } from 'antd';
import type { MenuProps } from 'antd';
import { useState } from 'react';

const { Header, Sider, Content } = Layout;

// 左侧导航菜单方案（默认）
export const AppLayout: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [collapsed, setCollapsed] = useState(false);

  // Ant Design v5 必须使用 items 属性
  const menuItems: MenuProps['items'] = [
    {
      key: 'order',
      icon: <ShoppingCartOutlined />,
      label: '订单管理',
      children: [
        { key: 'order-list', label: '订单列表' },
        { key: 'order-create', label: '新建订单' },
      ],
    },
    {
      key: 'store',
      icon: <ShopOutlined />,
      label: '门店管理',
      children: [
        { key: 'store-list', label: '门店列表' },
        { key: 'store-bindS', label: '门店绑定' },
      ],
    },
  ];

  return (
    <Layout style={{ minHeight: '100vh' }}>
      {/* Header - 白色背景 */}
      <Header style={{ background: '#fff', padding: '0 24px', display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
        <div className="header-left">
          <img src="/logo.png" alt="Logo" style={{ height: 32 }} />
          <span style={{ marginLeft: 12, fontWeight: 600 }}>商家中心</span>
        </div>
        <div className="header-right">
          {/* 企业切换器 */}
          <CompanySwitcher />
          {/* 消息中心 */}
          <MessageCenter />
          {/* 用户头像 */}
          <UserAvatar />
        </div>
      </Header>

      <Layout>
        {/* 左侧导航 - 白色背景 */}
        <Sider
          theme="light"
          collapsible
          collapsed={collapsed}
          onCollapse={setCollapsed}
          width={200}
        >
          <Menu
            mode="inline"
            defaultSelectedKeys={['order-list']}
            defaultOpenKeys={['order']}
            items={menuItems}
            style={{ borderRight: 0 }}
          />
        </Sider>

        <Content style={{ padding: 24, background: '#f5f5f5' }}>
          {children}
        </Content>
      </Layout>
    </Layout>
  );
};
```

---

## 五、面包屑（Breadcrumb）详细规范

### 5.1 概述

面包屑是辅助导航模式，帮助用户定位当前位置，并根据需要向上返回。

### 5.2 何时使用

| 场景 | 是否使用 | 说明 |
|-----|---------|------|
| 层级较深（>2级）且需要在多个层级节点跳转 | ✅ 使用 | 帮助用户快速返回上级 |
| 全局导航**能触达**的页面 | ❌ 不使用 | 只展示标题即可 |
| 页面层级较浅（≤2级） | ❌ 不使用 | 推荐使用返回按钮 |
| 有返回按钮的页面 | ❌ 不使用 | 不推荐同时使用 |

### 5.3 核心规则

> **关键**：面包屑和页面标题**二选一**，不要同时展示！

| 页面类型 | 展示方式 |
|---------|---------|
| 全局导航**能触达**的页面 | 只展示**页面标题** |
| 全局导航**触达不到**的更深层级 | 只展示**面包屑** |

### 5.4 面包屑格式

```
全局导航最子层标题 / 当前页面标题
```

示例：
- `订单列表 / 订单详情`
- `门店管理 / 门店详情`
- `二级导航 / 当前页面`

### 5.5 组件元素

```
┌────────────────────────────────────────────┐
│  ① 一级页面  /  ② 二级页面  /  ③ 当前页面    │
└────────────────────────────────────────────┘
     可点击         可点击         不可点击
```

| 元素 | 说明 |
|-----|------|
| 父级页面文字标签 | 可点击跳转到对应页面；每级限制 **12 个汉字**，超出显示 `...` |
| 分隔符 | 默认 `/`，可替换为其他分隔或指示元素 |
| 当前页面文字标签 | 显示当前页面名称，**不可点击** |

### 5.6 使用规则详解

#### 规则一：只展示标题（全局导航能触达的页面）

```
┌─────────────────────────────────────────────────────────────────────────┐
│ [Logo+平台名称]                    [企业切换▼]    [消息] [用户头像▼]     │
├────────────────┬────────────────────────────────────────────────────────┤
│                │  ┌─────────────────────────────────────────────────┐  │
│  ◇ 一级菜单展开 │  │  二级导航（标题）                                │  │
│    ├ 二级菜单选中│  │  ════════════════                                │  │
│    ├ 二级菜单未选│  │                                                  │  │
│    └ 二级菜单未选│  │  页面内容...                                     │  │
│                │  │                                                  │  │
│  ◇ 一级菜单收起 │  └─────────────────────────────────────────────────┘  │
└────────────────┴────────────────────────────────────────────────────────┘
```

#### 规则二：只展示面包屑（全局导航触达不到的页面）

```
┌─────────────────────────────────────────────────────────────────────────┐
│ [Logo+平台名称]                    [企业切换▼]    [消息] [用户头像▼]     │
├────────────────┬────────────────────────────────────────────────────────┤
│                │  ┌─────────────────────────────────────────────────┐  │
│  ◇ 一级菜单展开 │  │  二级导航 / 当前页面                              │  │
│    ├ 二级菜单选中│  │  ═══════════════════                              │  │
│    ├ 二级菜单未选│  │                                                  │  │
│    └ 二级菜单未选│  │  页面内容...                                     │  │
│                │  │                                                  │  │
│  ◇ 一级菜单收起 │  └─────────────────────────────────────────────────┘  │
└────────────────┴────────────────────────────────────────────────────────┘
```

### 5.7 代码示例

```tsx
import { Breadcrumb, Typography } from 'antd';

const { Title } = Typography;

// 情况一：全局导航能触达的页面 - 只展示标题
export const OrderListPage: React.FC = () => {
  return (
    <div className="page-container">
      {/* 只展示标题，不展示面包屑 */}
      <Title level={4} style={{ marginBottom: 16 }}>订单列表</Title>
      
      {/* 页面内容 */}
      <Card>...</Card>
    </div>
  );
};

// 情况二：全局导航触达不到的页面 - 只展示面包屑
export const OrderDetailPage: React.FC = () => {
  const navigate = useNavigate();

  return (
    <div className="page-container">
      {/* 只展示面包屑，不展示标题 */}
      <Breadcrumb
        items={[
          { 
            title: <a onClick={() => navigate('/order/list')}>订单列表</a>,
          },
          { title: '订单详情' },
        ]}
        style={{ marginBottom: 16 }}
      />
      
      {/* 页面内容 */}
      <Card>...</Card>
    </div>
  );
};

// 工具函数：根据页面层级决定展示标题还是面包屑
interface PageHeaderProps {
  title: string;
  breadcrumb?: { title: string; path?: string }[];
  isNavReachable: boolean; // 全局导航是否能触达此页面
}

export const PageHeader: React.FC<PageHeaderProps> = ({ 
  title, 
  breadcrumb, 
  isNavReachable 
}) => {
  const navigate = useNavigate();

  // 全局导航能触达 → 只展示标题
  if (isNavReachable) {
    return <Title level={4} style={{ marginBottom: 16 }}>{title}</Title>;
  }

  // 全局导航触达不到 → 只展示面包屑
  return (
    <Breadcrumb
      items={breadcrumb?.map((item, index, arr) => ({
        title: index < arr.length - 1 && item.path 
          ? <a onClick={() => navigate(item.path!)}>{item.title}</a>
          : item.title,
      })) || [{ title }]}
      style={{ marginBottom: 16 }}
    />
  );
};
```

---

## 六、反馈组件规范

### 6.1 Message 使用场景

| 场景 | 类型 | 示例 |
|-----|------|------|
| 操作成功 | success | 保存成功 |
| 操作失败 | error | 保存失败，请重试 |
| 警告提示 | warning | 该操作不可撤销 |
| 普通信息 | info | 数据已更新 |

### 6.2 Notification 使用场景

- 需要更详细说明的提示
- 需要用户手动关闭的通知
- 系统级消息推送

### 6.3 Alert 使用场景

- 页面级别的提示信息
- 需要持续展示的警告
- 表单顶部的错误汇总

```tsx
// 页面顶部错误提示
<Alert
  type="error"
  showIcon
  message="提交失败"
  description="请检查以下字段：订单号、门店名称"
  closable
/>
```
