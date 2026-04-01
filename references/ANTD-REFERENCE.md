# Ant Design API 参考

## 官方资源

- **Ant Design 文档**：https://ant.design
- **GitHub 仓库**：https://github.com/ant-design/ant-design
- **LLMs.txt**：https://ant.design/llms.txt
- **LLMs-full.txt**（完整版）：https://ant.design/llms-full.txt

---

## Ant Design v5 重要变更

### 1. items 属性替代 children

以下组件**必须使用 `items` 属性**，不再支持 JSX children：

| 组件 | v4 写法 | v5 写法 |
|-----|--------|--------|
| Menu | `<Menu><Menu.Item>` | `<Menu items={[...]} />` |
| Breadcrumb | `<Breadcrumb><Breadcrumb.Item>` | `<Breadcrumb items={[...]} />` |
| Steps | `<Steps><Steps.Step>` | `<Steps items={[...]} />` |
| Tabs | `<Tabs><Tabs.TabPane>` | `<Tabs items={[...]} />` |
| Dropdown | `<Dropdown overlay={menu}>` | `<Dropdown menu={{ items }} />` |

### 2. 示例代码

```tsx
// Menu
<Menu
  mode="inline"
  items={[
    { key: 'home', icon: <HomeOutlined />, label: '首页' },
    {
      key: 'order',
      icon: <ShoppingCartOutlined />,
      label: '订单管理',
      children: [
        { key: 'order-list', label: '订单列表' },
        { key: 'order-create', label: '新建订单' },
      ],
    },
  ]}
/>

// Breadcrumb
<Breadcrumb
  items={[
    { title: <a href="/">首页</a> },
    { title: <a href="/order">订单管理</a> },
    { title: '订单详情' },
  ]}
/>

// Tabs
<Tabs
  items={[
    { key: '1', label: '基本信息', children: <BasicInfo /> },
    { key: '2', label: '详细信息', children: <DetailInfo /> },
  ]}
/>

// Dropdown
<Dropdown
  menu={{
    items: [
      { key: 'edit', label: '编辑' },
      { key: 'delete', label: '删除', danger: true },
    ],
    onClick: handleMenuClick,
  }}
>
  <a>更多操作</a>
</Dropdown>
```

---

## 常用组件 API 速查

### Table

```tsx
import { Table } from 'antd';
import type { ColumnsType, TablePaginationConfig } from 'antd/es/table';

interface DataType {
  id: string;
  name: string;
}

const columns: ColumnsType<DataType> = [
  { title: '名称', dataIndex: 'name', key: 'name' },
];

<Table<DataType>
  rowKey="id"
  columns={columns}
  dataSource={data}
  loading={loading}
  pagination={{
    current: 1,
    pageSize: 10,
    total: 100,
    showSizeChanger: true,
    showQuickJumper: true,
    showTotal: (total) => `共 ${total} 条`,
  }}
  onChange={(pagination, filters, sorter) => {}}
/>
```

### Form

```tsx
import { Form, Input, Button } from 'antd';

interface FormValues {
  username: string;
  password: string;
}

const [form] = Form.useForm<FormValues>();

<Form
  form={form}
  layout="horizontal"
  labelCol={{ span: 4 }}
  wrapperCol={{ span: 20 }}
  labelAlign="right"
  onFinish={(values) => console.log(values)}
>
  <Form.Item
    name="username"
    label="用户名"
    rules={[{ required: true, message: '请输入用户名' }]}
  >
    <Input placeholder="请输入" />
  </Form.Item>
  
  <Form.Item>
    <Button type="primary" htmlType="submit">提交</Button>
  </Form.Item>
</Form>
```

### Modal

```tsx
import { Modal, Button } from 'antd';

const [open, setOpen] = useState(false);

<Modal
  title="标题"
  open={open}
  onOk={handleOk}
  onCancel={() => setOpen(false)}
  confirmLoading={loading}
  width={520}
  destroyOnClose
>
  {/* 内容 */}
</Modal>

// 确认框
Modal.confirm({
  title: '确认删除？',
  content: '删除后无法恢复',
  okText: '确认',
  cancelText: '取消',
  onOk: () => handleDelete(),
});
```

### Select

```tsx
import { Select } from 'antd';

<Select
  placeholder="请选择"
  allowClear
  showSearch
  optionFilterProp="label"
  options={[
    { value: '1', label: '选项一' },
    { value: '2', label: '选项二' },
  ]}
  onChange={(value) => console.log(value)}
/>

// 多选
<Select
  mode="multiple"
  placeholder="请选择"
  options={options}
/>
```

### DatePicker

```tsx
import { DatePicker } from 'antd';
import dayjs from 'dayjs';

// 单日期
<DatePicker
  format="YYYY-MM-DD"
  placeholder="请选择日期"
  onChange={(date, dateString) => console.log(dateString)}
/>

// 日期范围
<DatePicker.RangePicker
  format="YYYY-MM-DD"
  placeholder={['开始日期', '结束日期']}
/>

// 设置默认值
<DatePicker defaultValue={dayjs('2024-01-01')} />
```

### Message & Notification

```tsx
import { message, notification } from 'antd';

// Message（轻提示）
message.success('操作成功');
message.error('操作失败');
message.warning('警告');
message.info('提示');

// Notification（通知）
notification.success({
  message: '操作成功',
  description: '您的订单已提交成功',
});

notification.error({
  message: '操作失败',
  description: '请检查网络连接后重试',
});
```

---

## 主题定制

### ConfigProvider

```tsx
import { ConfigProvider } from 'antd';
import zhCN from 'antd/locale/zh_CN';

<ConfigProvider
  locale={zhCN}
  theme={{
    token: {
      colorPrimary: '#1890ff',
      borderRadius: 4,
    },
    components: {
      Button: {
        colorPrimary: '#1890ff',
      },
    },
  }}
>
  <App />
</ConfigProvider>
```

---

## 图标使用

```tsx
import {
  SearchOutlined,
  PlusOutlined,
  EditOutlined,
  DeleteOutlined,
  DownloadOutlined,
  UploadOutlined,
  SettingOutlined,
  UserOutlined,
  HomeOutlined,
  ShopOutlined,
  ShoppingCartOutlined,
} from '@ant-design/icons';

// 在按钮中使用
<Button type="primary" icon={<PlusOutlined />}>新建</Button>

// 在 Menu 中使用
{ key: 'home', icon: <HomeOutlined />, label: '首页' }
```

---

## TypeScript 类型导入

```tsx
// Table
import type { ColumnsType, TablePaginationConfig } from 'antd/es/table';

// Form
import type { FormInstance, FormProps } from 'antd/es/form';
import type { Rule } from 'antd/es/form';

// Menu
import type { MenuProps, MenuInfo } from 'antd/es/menu';

// Modal
import type { ModalProps } from 'antd/es/modal';

// Select
import type { SelectProps, DefaultOptionType } from 'antd/es/select';
```
