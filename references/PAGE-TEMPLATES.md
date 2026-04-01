# B 端页面模版代码示例

## 一、列表页模版（List Page）

### 1.1 结构

```
面包屑
├── 筛选区
├── 数据概览（可选）
├── 表格区
└── 分页
```

### 1.2 完整示例

```tsx
import React, { useState, useEffect } from 'react';
import { Breadcrumb, Card, Table, Space, Button, Tag, Popconfirm, message } from 'antd';
import type { ColumnsType } from 'antd/es/table';
import dayjs from 'dayjs';

// 类型定义
interface Order {
  id: string;
  orderNo: string;
  storeName: string;
  amount: number;
  status: 'pending' | 'processing' | 'success' | 'failed';
  createdAt: string;
}

interface FilterParams {
  orderNo?: string;
  storeName?: string;
  status?: string;
  dateRange?: [string, string];
}

// 状态映射
const statusMap = {
  pending: { text: '待处理', color: 'orange' },
  processing: { text: '处理中', color: 'blue' },
  success: { text: '已完成', color: 'green' },
  failed: { text: '失败', color: 'red' },
};

export const OrderListPage: React.FC = () => {
  const [loading, setLoading] = useState(false);
  const [dataSource, setDataSource] = useState<Order[]>([]);
  const [pagination, setPagination] = useState({ current: 1, pageSize: 10, total: 0 });
  const [filterParams, setFilterParams] = useState<FilterParams>({});

  // 获取数据
  const fetchData = async (params: FilterParams, page: number, pageSize: number) => {
    setLoading(true);
    try {
      // const res = await api.getOrderList({ ...params, page, pageSize });
      // setDataSource(res.data.list);
      // setPagination(prev => ({ ...prev, total: res.data.total }));
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData(filterParams, pagination.current, pagination.pageSize);
  }, []);

  // 查询
  const handleSearch = (values: FilterParams) => {
    setFilterParams(values);
    setPagination(prev => ({ ...prev, current: 1 }));
    fetchData(values, 1, pagination.pageSize);
  };

  // 重置
  const handleReset = () => {
    setFilterParams({});
    setPagination(prev => ({ ...prev, current: 1 }));
    fetchData({}, 1, pagination.pageSize);
  };

  // 删除
  const handleDelete = async (record: Order) => {
    // await api.deleteOrder(record.id);
    message.success('删除成功');
    fetchData(filterParams, pagination.current, pagination.pageSize);
  };

  // 表格列定义
  const columns: ColumnsType<Order> = [
    {
      title: '订单号',
      dataIndex: 'orderNo',
      width: 180,
    },
    {
      title: '门店名称',
      dataIndex: 'storeName',
      width: 200,
    },
    {
      title: '金额',
      dataIndex: 'amount',
      width: 120,
      align: 'right',
      render: (val) => `¥${val.toFixed(2)}`,
    },
    {
      title: '状态',
      dataIndex: 'status',
      width: 100,
      align: 'center',
      render: (status: keyof typeof statusMap) => (
        <Tag color={statusMap[status].color}>{statusMap[status].text}</Tag>
      ),
    },
    {
      title: '创建时间',
      dataIndex: 'createdAt',
      width: 180,
      render: (val) => dayjs(val).format('YYYY-MM-DD HH:mm:ss'),
    },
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
    },
  ];

  return (
    <div className="page-container">
      {/* 面包屑 */}
      <Breadcrumb
        items={[
          { title: '订单管理' },
          { title: '订单列表' },
        ]}
        style={{ marginBottom: 16 }}
      />

      {/* 筛选区 */}
      <Card style={{ marginBottom: 16 }}>
        <OrderFilter onSearch={handleSearch} onReset={handleReset} />
      </Card>

      {/* 表格区 */}
      <Card>
        <Table
          rowKey="id"
          loading={loading}
          columns={columns}
          dataSource={dataSource}
          pagination={{
            ...pagination,
            showSizeChanger: true,
            showQuickJumper: true,
            showTotal: (total) => `共 ${total} 条`,
            onChange: (page, pageSize) => {
              setPagination(prev => ({ ...prev, current: page, pageSize }));
              fetchData(filterParams, page, pageSize);
            },
          }}
        />
      </Card>
    </div>
  );
};
```

---

## 二、表单页模版（Form Page）

### 2.1 结构

```
面包屑
├── 表单区
│   ├── 基本信息分组
│   ├── 详细信息分组（可选）
│   └── ...
└── 操作按钮（固定底部或表单内）
```

### 2.2 完整示例

```tsx
import React, { useState, useEffect } from 'react';
import { Breadcrumb, Card, Form, Input, Select, DatePicker, Button, Space, message } from 'antd';
import { useParams, useNavigate } from 'react-router-dom';
import dayjs from 'dayjs';

interface OrderFormValues {
  orderNo: string;
  storeName: string;
  storeId: string;
  amount: number;
  remark?: string;
  deliveryDate: dayjs.Dayjs;
}

export const OrderFormPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [form] = Form.useForm<OrderFormValues>();
  const [loading, setLoading] = useState(false);
  const [submitting, setSubmitting] = useState(false);

  const isEdit = !!id;
  const pageTitle = isEdit ? '编辑订单' : '新建订单';

  // 编辑模式：获取详情
  useEffect(() => {
    if (isEdit) {
      setLoading(true);
      // api.getOrderDetail(id).then(res => {
      //   form.setFieldsValue({
      //     ...res.data,
      //     deliveryDate: dayjs(res.data.deliveryDate),
      //   });
      // }).finally(() => setLoading(false));
    }
  }, [id]);

  // 提交
  const handleSubmit = async (values: OrderFormValues) => {
    setSubmitting(true);
    try {
      const submitData = {
        ...values,
        deliveryDate: values.deliveryDate.format('YYYY-MM-DD'),
      };
      // if (isEdit) {
      //   await api.updateOrder(id, submitData);
      // } else {
      //   await api.createOrder(submitData);
      // }
      message.success(`${isEdit ? '更新' : '创建'}成功`);
      navigate('/order/list');
    } catch (error) {
      message.error(`${isEdit ? '更新' : '创建'}失败`);
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="page-container">
      {/* 面包屑 */}
      <Breadcrumb
        items={[
          { title: <a onClick={() => navigate('/order/list')}>订单管理</a> },
          { title: pageTitle },
        ]}
        style={{ marginBottom: 16 }}
      />

      {/* 表单区 */}
      <Card loading={loading}>
        <Form
          form={form}
          layout="horizontal"
          labelCol={{ span: 4 }}
          wrapperCol={{ span: 16 }}
          labelAlign="right"
          onFinish={handleSubmit}
        >
          {/* 基本信息 */}
          <Form.Item
            name="orderNo"
            label="订单号"
            rules={[{ required: true, message: '请输入订单号' }]}
          >
            <Input placeholder="请输入订单号" maxLength={32} />
          </Form.Item>

          <Form.Item
            name="storeId"
            label="门店"
            rules={[{ required: true, message: '请选择门店' }]}
          >
            <Select placeholder="请选择门店" options={[]} />
          </Form.Item>

          <Form.Item
            name="amount"
            label="金额"
            rules={[{ required: true, message: '请输入金额' }]}
          >
            <Input type="number" placeholder="请输入金额" addonBefore="¥" />
          </Form.Item>

          <Form.Item
            name="deliveryDate"
            label="交付日期"
            rules={[{ required: true, message: '请选择交付日期' }]}
          >
            <DatePicker style={{ width: '100%' }} />
          </Form.Item>

          <Form.Item name="remark" label="备注">
            <Input.TextArea rows={4} placeholder="请输入备注" maxLength={500} showCount />
          </Form.Item>

          {/* 操作按钮 */}
          <Form.Item wrapperCol={{ offset: 4, span: 16 }}>
            <Space>
              <Button type="primary" htmlType="submit" loading={submitting}>
                {isEdit ? '保存' : '提交'}
              </Button>
              <Button onClick={() => navigate(-1)}>取消</Button>
            </Space>
          </Form.Item>
        </Form>
      </Card>
    </div>
  );
};
```

---

## 三、详情页模版（Detail Page）

### 3.1 结构

```
面包屑
├── 基本信息卡片（Descriptions）
├── 详细信息卡片（可选）
├── 关联数据表格（可选）
└── 操作按钮
```

### 3.2 完整示例

```tsx
import React, { useState, useEffect } from 'react';
import { Breadcrumb, Card, Descriptions, Tag, Space, Button, Spin } from 'antd';
import { useParams, useNavigate } from 'react-router-dom';
import dayjs from 'dayjs';

interface OrderDetail {
  id: string;
  orderNo: string;
  storeName: string;
  amount: number;
  status: string;
  createdAt: string;
  updatedAt: string;
  remark?: string;
}

const statusMap: Record<string, { text: string; color: string }> = {
  pending: { text: '待处理', color: 'orange' },
  processing: { text: '处理中', color: 'blue' },
  success: { text: '已完成', color: 'green' },
  failed: { text: '失败', color: 'red' },
};

export const OrderDetailPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [loading, setLoading] = useState(true);
  const [detail, setDetail] = useState<OrderDetail | null>(null);

  useEffect(() => {
    if (id) {
      // api.getOrderDetail(id).then(res => {
      //   setDetail(res.data);
      // }).finally(() => setLoading(false));
    }
  }, [id]);

  if (loading) {
    return <Spin size="large" style={{ display: 'block', margin: '100px auto' }} />;
  }

  if (!detail) {
    return <div>订单不存在</div>;
  }

  return (
    <div className="page-container">
      {/* 面包屑 */}
      <Breadcrumb
        items={[
          { title: <a onClick={() => navigate('/order/list')}>订单管理</a> },
          { title: '订单详情' },
        ]}
        style={{ marginBottom: 16 }}
      />

      {/* 基本信息 */}
      <Card title="基本信息" style={{ marginBottom: 16 }}>
        <Descriptions column={2}>
          <Descriptions.Item label="订单号">{detail.orderNo}</Descriptions.Item>
          <Descriptions.Item label="门店名称">{detail.storeName}</Descriptions.Item>
          <Descriptions.Item label="金额">¥{detail.amount.toFixed(2)}</Descriptions.Item>
          <Descriptions.Item label="状态">
            <Tag color={statusMap[detail.status]?.color}>
              {statusMap[detail.status]?.text}
            </Tag>
          </Descriptions.Item>
          <Descriptions.Item label="创建时间">
            {dayjs(detail.createdAt).format('YYYY-MM-DD HH:mm:ss')}
          </Descriptions.Item>
          <Descriptions.Item label="更新时间">
            {dayjs(detail.updatedAt).format('YYYY-MM-DD HH:mm:ss')}
          </Descriptions.Item>
          <Descriptions.Item label="备注" span={2}>
            {detail.remark || '-'}
          </Descriptions.Item>
        </Descriptions>
      </Card>

      {/* 操作按钮 */}
      <Card>
        <Space>
          <Button type="primary" onClick={() => navigate(`/order/edit/${id}`)}>
            编辑
          </Button>
          <Button onClick={() => navigate(-1)}>返回</Button>
        </Space>
      </Card>
    </div>
  );
};
```

---

## 四、报错页模版（Error Page）

### 4.1 常见类型

| 错误码 | 场景 | 描述 |
|-------|------|------|
| 403 | 无权限 | 您没有权限访问此页面 |
| 404 | 页面不存在 | 抱歉，您访问的页面不存在 |
| 500 | 服务器错误 | 抱歉，服务器出错了 |

### 4.2 完整示例

```tsx
import React from 'react';
import { Result, Button } from 'antd';
import { useNavigate } from 'react-router-dom';

// 404 页面
export const NotFoundPage: React.FC = () => {
  const navigate = useNavigate();
  
  return (
    <Result
      status="404"
      title="404"
      subTitle="抱歉，您访问的页面不存在"
      extra={
        <Button type="primary" onClick={() => navigate('/')}>
          返回首页
        </Button>
      }
    />
  );
};

// 403 页面
export const ForbiddenPage: React.FC = () => {
  const navigate = useNavigate();
  
  return (
    <Result
      status="403"
      title="403"
      subTitle="抱歉，您没有权限访问此页面"
      extra={
        <Button type="primary" onClick={() => navigate('/')}>
          返回首页
        </Button>
      }
    />
  );
};

// 500 页面
export const ServerErrorPage: React.FC = () => {
  const navigate = useNavigate();
  
  return (
    <Result
      status="500"
      title="500"
      subTitle="抱歉，服务器出错了"
      extra={
        <Button type="primary" onClick={() => navigate('/')}>
          返回首页
        </Button>
      }
    />
  );
};
```

---

## 五、筛选组件封装示例

### 5.1 BusinessFilter 组件

```tsx
import React from 'react';
import { Form, Row, Col, Input, Select, DatePicker, Button, Space } from 'antd';
import type { FormInstance } from 'antd';

export interface FilterField {
  name: string;
  label: string;
  type: 'input' | 'select' | 'datePicker' | 'rangePicker';
  placeholder?: string;
  options?: { label: string; value: string | number }[];
  span?: number; // 占用列数，默认 1
}

interface BusinessFilterProps {
  fields: FilterField[];
  onSearch: (values: Record<string, any>) => void;
  onReset: () => void;
  form?: FormInstance;
}

export const BusinessFilter: React.FC<BusinessFilterProps> = ({
  fields,
  onSearch,
  onReset,
  form: propForm,
}) => {
  const [internalForm] = Form.useForm();
  const form = propForm || internalForm;
  
  const showResetButton = fields.length > 3;

  const renderField = (field: FilterField) => {
    switch (field.type) {
      case 'select':
        return <Select placeholder={field.placeholder || '请选择'} options={field.options} allowClear />;
      case 'datePicker':
        return <DatePicker style={{ width: '100%' }} placeholder={field.placeholder} />;
      case 'rangePicker':
        return <DatePicker.RangePicker style={{ width: '100%' }} />;
      default:
        return <Input placeholder={field.placeholder || '请输入'} allowClear />;
    }
  };

  const handleReset = () => {
    form.resetFields();
    onReset();
  };

  return (
    <Form form={form} onFinish={onSearch}>
      <Row gutter={[16, 16]}>
        {fields.map((field) => (
          <Col span={(field.span || 1) * 6} key={field.name}>
            <Form.Item
              name={field.name}
              label={field.label}
              labelCol={{ flex: '0 0 80px' }}
              labelAlign="right"
              style={{ marginBottom: 0 }}
            >
              {renderField(field)}
            </Form.Item>
          </Col>
        ))}
        <Col span={6} style={{ textAlign: 'right' }}>
          <Space>
            <Button type="primary" htmlType="submit">查询</Button>
            {showResetButton && <Button onClick={handleReset}>重置</Button>}
          </Space>
        </Col>
      </Row>
    </Form>
  );
};
```

### 5.2 使用示例

```tsx
const filterFields: FilterField[] = [
  { name: 'orderNo', label: '订单号', type: 'input' },
  { name: 'storeName', label: '门店', type: 'input' },
  { name: 'status', label: '状态', type: 'select', options: statusOptions },
  { name: 'dateRange', label: '日期', type: 'rangePicker', span: 2 },
];

<BusinessFilter
  fields={filterFields}
  onSearch={handleSearch}
  onReset={handleReset}
/>
```
