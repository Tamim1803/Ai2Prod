<script setup lang="ts">
import { ref } from 'vue'
import { RouterLink } from 'vue-router'

const isMenuOpen = ref(false)

const toggleMenu = () => {
  isMenuOpen.value = !isMenuOpen.value
}

const closeMenu = () => {
  isMenuOpen.value = false
}
</script>

<template>
  <nav class="bg-white shadow-lg sticky top-0 z-50 border-b border-gray-100">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex justify-between items-center h-16">
        <!-- Logo -->
        <div class="flex-shrink-0">
          <RouterLink to="/" class="flex items-center space-x-2" @click="closeMenu">
            <div class="w-8 h-8 bg-gradient-to-br from-primary-500 to-primary-700 rounded-lg flex items-center justify-center">
              <span class="text-white font-bold text-sm">AI</span>
            </div>
            <span class="text-2xl font-bold bg-gradient-to-r from-primary-600 to-primary-800 bg-clip-text text-transparent">
              AI2Prod
            </span>
          </RouterLink>
        </div>

        <!-- Desktop Menu -->
        <div class="hidden md:flex items-center space-x-8">
          <div class="flex items-center space-x-8">
            <RouterLink
              to="/"
              class="text-gray-700 hover:text-primary-600 px-3 py-2 text-sm font-medium transition-all duration-200 relative group"
              :class="{ 'text-primary-600': $route.name === 'Home' }"
            >
              Home
              <span class="absolute bottom-0 left-0 w-0 h-0.5 bg-primary-600 transition-all duration-200 group-hover:w-full" 
                    :class="{ 'w-full': $route.name === 'Home' }"></span>
            </RouterLink>
            
            <RouterLink
              to="/about"
              class="text-gray-700 hover:text-primary-600 px-3 py-2 text-sm font-medium transition-all duration-200 relative group"
              :class="{ 'text-primary-600': $route.name === 'About' }"
            >
              About
              <span class="absolute bottom-0 left-0 w-0 h-0.5 bg-primary-600 transition-all duration-200 group-hover:w-full"
                    :class="{ 'w-full': $route.name === 'About' }"></span>
            </RouterLink>
            
            <RouterLink
              to="/services"
              class="text-gray-700 hover:text-primary-600 px-3 py-2 text-sm font-medium transition-all duration-200 relative group"
              :class="{ 'text-primary-600': $route.name === 'Services' }"
            >
              Services
              <span class="absolute bottom-0 left-0 w-0 h-0.5 bg-primary-600 transition-all duration-200 group-hover:w-full"
                    :class="{ 'w-full': $route.name === 'Services' }"></span>
            </RouterLink>
            
            <RouterLink
              to="/contact"
              class="text-gray-700 hover:text-primary-600 px-3 py-2 text-sm font-medium transition-all duration-200 relative group"
              :class="{ 'text-primary-600': $route.name === 'Contact' }"
            >
              Contact
              <span class="absolute bottom-0 left-0 w-0 h-0.5 bg-primary-600 transition-all duration-200 group-hover:w-full"
                    :class="{ 'w-full': $route.name === 'Contact' }"></span>
            </RouterLink>
          </div>
          
          <!-- Get Started Button -->
          <RouterLink
            to="/get-started"
            class="bg-gradient-to-r from-primary-600 to-primary-700 hover:from-primary-700 hover:to-primary-800 text-white px-6 py-2.5 rounded-lg text-sm font-semibold transition-all duration-200 transform hover:scale-105 hover:shadow-lg focus:outline-none focus:ring-2 focus:ring-primary-500 focus:ring-offset-2"
          >
            Get Started
          </RouterLink>
        </div>

        <!-- Mobile menu button -->
        <div class="md:hidden">
          <button
            @click="toggleMenu"
            class="text-gray-700 hover:text-primary-600 focus:outline-none focus:text-primary-600 p-2 rounded-lg transition-colors duration-200"
          >
            <svg class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path v-if="!isMenuOpen" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16" />
              <path v-else stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>
      </div>

      <!-- Mobile Menu -->
      <div v-show="isMenuOpen" class="md:hidden border-t border-gray-100">
        <div class="px-2 pt-4 pb-6 space-y-2 bg-white">
          <RouterLink
            to="/"
            @click="closeMenu"
            class="block px-4 py-3 text-gray-700 hover:text-primary-600 hover:bg-primary-50 font-medium transition-all duration-200 rounded-lg"
            :class="{ 'text-primary-600 bg-primary-50': $route.name === 'Home' }"
          >
            Home
          </RouterLink>
          
          <RouterLink
            to="/about"
            @click="closeMenu"
            class="block px-4 py-3 text-gray-700 hover:text-primary-600 hover:bg-primary-50 font-medium transition-all duration-200 rounded-lg"
            :class="{ 'text-primary-600 bg-primary-50': $route.name === 'About' }"
          >
            About
          </RouterLink>
          
          <RouterLink
            to="/services"
            @click="closeMenu"
            class="block px-4 py-3 text-gray-700 hover:text-primary-600 hover:bg-primary-50 font-medium transition-all duration-200 rounded-lg"
            :class="{ 'text-primary-600 bg-primary-50': $route.name === 'Services' }"
          >
            Services
          </RouterLink>
          
          <RouterLink
            to="/contact"
            @click="closeMenu"
            class="block px-4 py-3 text-gray-700 hover:text-primary-600 hover:bg-primary-50 font-medium transition-all duration-200 rounded-lg"
            :class="{ 'text-primary-600 bg-primary-50': $route.name === 'Contact' }"
          >
            Contact
          </RouterLink>
          
          <div class="pt-2">
            <RouterLink
              to="/get-started"
              @click="closeMenu"
              class="block w-full bg-gradient-to-r from-primary-600 to-primary-700 hover:from-primary-700 hover:to-primary-800 text-white px-4 py-3 rounded-lg text-center font-semibold transition-all duration-200"
            >
              Get Started
            </RouterLink>
          </div>
        </div>
      </div>
    </div>
  </nav>
</template>