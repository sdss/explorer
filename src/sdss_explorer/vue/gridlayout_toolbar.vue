<template>
  <div>
    <div v-if="gridlayout_loaded" style="padding: 0px; width: 100%;">
       <!-- a plain <grid-layout> tag is resolved before the v-if, when the
            component is not registered yet, which makes Vue 3 warn -->
       <component :is="'grid-layout'"
            v-model:layout="grid_layout"
            :row-height="36"
            :is-draggable="draggable"
            :is-resizable="resizable"
            :responsive="true"
            :is-mirrored="false"
            :vertical-compact="true"
            :auto-size="true"
            :prevent-collision="false"
            :margin="[10, 10]"
            :use-css-transforms="true"
    >

        <component :is="'grid-item'" v-for="item in grid_layout"
                   :x="item.x"
                   :y="item.y"
                   :w="item.w"
                   :h="item.h"
                   :i="item.i"
                   :key="item.i"
                   :min-h="item.minH"
                   :max-h="item.maxH"
                   @resized="resizedEvent"
                   drag-ignore-from=".no-drag"
                   drag-allow-from=".v-toolbar"
        >
            <!-- title on a wrapper: in Vuetify 3, v-toolbar's title prop renders visible text -->
            <div class="explorer-drag-bar" title="Click on this toolbar to drag.">
              <v-toolbar color="blue-grey" height="22">
                <v-spacer></v-spacer>
                <v-btn icon size="small" variant="text" class="no-drag mr-1" @click.stop="openSettings(item.i)">
                  <span style="color: #ffffff; font-size: 25px; line-height: 25px; font-weight: 700;">⚙</span>
                </v-btn>
              </v-toolbar>
            </div>
            <div v-if="!items[item.i]"
                :class="$vuetify.theme.current.dark ? 'bg-grey-darken-3' : 'bg-grey-lighten-3'"
                class="rounded elevation-2 pa-4 d-flex justify-center align-center"
                style="min-height: 150px">
              <v-progress-circular
                indeterminate
                color="primary"
                size="40"
              ></v-progress-circular>
            </div>
            <div v-if="items[item.i]"
                  class="no-drag">
              <jupyter-widget :widget="items[item.i]" :key="'child_' + item.i"></jupyter-widget>
            </div>
        </component>
    </component>

    </div>
  </div>
</template>

<script>
module.exports = {
    async created() {
      this.gridlayout_loaded = false

      // grid-layout-plus is the Vue 3 port of vue-grid-layout, with the same
      // props and events. ipyvue runs this script as a blob module, which cannot
      // resolve a relative url, so we make the url absolute.
      const url = new URL(`${this.getCdn()}/grid-layout-plus@1.1.1/dist/grid-layout-plus.mjs`, document.baseURI).href;
      const {GridLayout, GridItem} = await import(url);
      this.$options.components['grid-item'] = GridItem;
      this.$options.components['grid-layout'] = GridLayout;
      this.gridlayout_loaded = true;
    },
    methods: {
        openSettings(i) {
          // Sync clicked grid-item id back to Python so ObjectGrid can open settings.
          this.selected_settings_i = i;
        },
        resizedEvent(i, newH, newW, newHPx, newWPx) {
          // this will cause bokeh to layout itself
          window.dispatchEvent(new Event('resize'));
        },
        getBaseUrl() {
          if (window.solara && window.solara.rootPath !== undefined) {
            return solara.rootPath + "/";
          }
          if (document.getElementsByTagName("base").length) {
            return "./";
          }
          let base = document.body.dataset.baseUrl || document.baseURI;
          if (!base.endsWith('/')) {
            base += '/';
          }
          return base
        },
        getCdn() {
          return (window.solara && window.solara.cdn) || `${this.getBaseUrl()}_solara/cdn`;
        },
    }
}
</script>

<style id="grid_layout">
.vgl-item > div {
  height: 97%;
}

.vgl-item > div.explorer-drag-bar {
  height: auto;
}
</style>
