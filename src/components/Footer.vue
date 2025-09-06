<template>
  <footer class="bg-gray-900 text-white">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <div class="grid grid-cols-1 md:grid-cols-4 gap-8">
        <div class="col-span-1 md:col-span-2">
          <h3 class="text-2xl font-bold mb-4">AI2Prod</h3>
          <p class="text-gray-300 mb-4 max-w-md">
            Transforming ideas into production-ready AI solutions. 
            We help businesses leverage artificial intelligence for growth and innovation.
          </p>
        </div>
        
        <div>
          <h4 class="text-lg font-semibold mb-4">Quick Links</h4>
          <ul class="space-y-2">
            <li>
              <RouterLink to="/" class="text-gray-300 hover:text-white transition-colors">
                Home
              </RouterLink>
            </li>
            <li>
              <RouterLink to="/get-started" class="text-gray-300 hover:text-white transition-colors">
                Get Started
              </RouterLink>
            </li>
            <li>
              <RouterLink to="/contact" class="text-gray-300 hover:text-white transition-colors">
                Contact
              </RouterLink>
            </li>
          </ul>
        </div>
        
        <div>
          <h4 class="text-lg font-semibold mb-4">Contact Info</h4>
          <ul class="space-y-2 text-gray-300">
            <li>Email: info@ai2prod.com</li>
            <li>Phone: +1 (555) 123-4567</li>
          </ul>
        </div>
      </div>
      
      <div class="border-t border-gray-800 mt-8 pt-8 text-center text-gray-400">
        <p>&copy; 2025 AI2Prod. All rights reserved.</p>
      </div>
    </div>
  </footer>
</template>