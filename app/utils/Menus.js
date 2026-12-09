import {
  LayoutDashboard,
  Activity,
  Gauge,
  KeyRound,
  Globe,
  Layers
} from 'lucide-vue-next';

export const sidebarMenus = [
  {
    category: 'AI Relay Gateway',
    items: [
      {
        title: 'Ringkasan',
        path: '/dashboard',
        icon: LayoutDashboard,
        badge: null,
      },
      {
        title: 'Usage',
        path: '/dashboard/usage',
        icon: Activity,
        badge: 'Live',
      },
      {
        title: 'Quota',
        path: '/dashboard/quota',
        icon: Gauge,
        badge: null,
      },
      {
        title: 'Akun',
        path: '/dashboard/accounts',
        icon: KeyRound,
        badge: null,
      },
    ],
  },
  {
    category: 'Sistem & Publik',
    items: [
      {
        title: 'Layanan',
        path: '/dashboard/data',
        icon: Layers,
        badge: null,
      },
      {
        title: 'Portal',
        path: '/',
        icon: Globe,
        badge: 'Web',
      },
    ],
  },
];
