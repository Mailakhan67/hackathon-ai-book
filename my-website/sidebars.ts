import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

/**
 * Creating a sidebar enables you to:
 - create an ordered group of docs
 - render a sidebar for each doc of that group
 - provide next/previous navigation

 The sidebars can be generated from the filesystem, or explicitly defined here.

 Create as many sidebars as you want.
 */
const sidebars: SidebarsConfig = {
  // By default, Docusaurus generates a sidebar from the docs folder structure
  tutorialSidebar: [
    'intro',
    {
      type: 'category',
      label: 'ROS 2',
      link: {type: 'doc', id: 'ros2/index'},
      items: [],
    },
    {
      type: 'category',
      label: 'Digital Twin',
      link: {type: 'doc', id: 'digital-twin/index'},
      items: [],
    },
    {
      type: 'category',
      label: 'NVIDIA Isaac',
      link: {type: 'doc', id: 'nvidia-isaac/index'},
      items: [],
    },
    {
      type: 'category',
      label: 'Vision-Language-Action (VLA)',
      link: {type: 'doc', id: 'vla/index'},
      items: [],
    },
    {
      type: 'category',
      label: 'Capstone',
      link: {type: 'doc', id: 'capstone/index'},
      items: [],
    },
  ],

  // But you can create a sidebar manually
  /*
  tutorialSidebar: [
    'intro',
    'hello',
    {
      type: 'category',
      label: 'Tutorial',
      items: ['tutorial-basics/create-a-document'],
    },
  ],
   */
};

export default sidebars;
