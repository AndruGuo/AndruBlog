// 图片原生懒加载：渲染时给所有 <img> 加 loading="lazy"
hexo.extend.filter.register('after_post_render', data => {
  data.content = data.content.replace(/<img(?![^>]*loading=)/g, '<img loading="lazy"');
  return data;
});
