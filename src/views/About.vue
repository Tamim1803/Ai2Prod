<template>
  <div class="min-h-screen bg-gray-50 py-12">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <!-- Header -->
      <div class="text-center mb-16">
        <h1 class="text-4xl md:text-5xl font-bold text-gray-900 mb-6">
          About AI2Prod
        </h1>
        <p class="text-xl text-gray-600 max-w-3xl mx-auto">
          We're a team of AI experts dedicated to transforming businesses through intelligent automation and innovative solutions.
        </p>
      </div>

      <!-- Mission Section -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-12 mb-20">
        <div class="space-y-6">
          <h2 class="text-3xl font-bold text-gray-900">Our Mission</h2>
          <p class="text-lg text-gray-600 leading-relaxed">
            At AI2Prod, we believe that artificial intelligence should be accessible to businesses of all sizes. 
            Our mission is to bridge the gap between cutting-edge AI research and practical business applications.
          </p>
          <p class="text-lg text-gray-600 leading-relaxed">
            We specialize in developing custom AI solutions that drive real business value, from automating 
            repetitive tasks to uncovering insights from complex data patterns.
          </p>
        </div>
        
        <div class="bg-white rounded-xl shadow-lg p-8">
          <h3 class="text-2xl font-bold text-gray-900 mb-6">Why Choose Us?</h3>
          <ul class="space-y-4">
            <li class="flex items-start space-x-3">
              <div class="w-6 h-6 bg-primary-100 rounded-full flex items-center justify-center flex-shrink-0 mt-0.5">
                <svg class="w-3 h-3 text-primary-600" fill="currentColor" viewBox="0 0 20 20">
                  <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path>
                </svg>
              </div>
              <span class="text-gray-700">Expert team with 10+ years of AI experience</span>
            </li>
            <li class="flex items-start space-x-3">
              <div class="w-6 h-6 bg-primary-100 rounded-full flex items-center justify-center flex-shrink-0 mt-0.5">
                <svg class="w-3 h-3 text-primary-600" fill="currentColor" viewBox="0 0 20 20">
                  <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path>
                </svg>
              </div>
              <span class="text-gray-700">Proven track record across multiple industries</span>
            </li>
            <li class="flex items-start space-x-3">
              <div class="w-6 h-6 bg-primary-100 rounded-full flex items-center justify-center flex-shrink-0 mt-0.5">
                <svg class="w-3 h-3 text-primary-600" fill="currentColor" viewBox="0 0 20 20">
                  <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path>
                </svg>
              </div>
              <span class="text-gray-700">End-to-end support from concept to deployment</span>
            </li>
            <li class="flex items-start space-x-3">
              <div class="w-6 h-6 bg-primary-100 rounded-full flex items-center justify-center flex-shrink-0 mt-0.5">
                <svg class="w-3 h-3 text-primary-600" fill="currentColor" viewBox="0 0 20 20">
                  <path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path>
                </svg>
              </div>
              <span class="text-gray-700">Scalable solutions that grow with your business</span>
            </li>
          </ul>
        </div>
      </div>

      <!-- Team Section -->
      <div class="text-center mb-16">
        <h2 class="text-3xl font-bold text-gray-900 mb-4">Our Team</h2>
        <p class="text-xl text-gray-600 max-w-3xl mx-auto">
          Meet the experts behind AI2Prod's innovative solutions
        </p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-8 mb-20">
        <div class="bg-white rounded-xl shadow-lg p-6 text-center">
          <div class="w-24 h-24 bg-gradient-to-br from-primary-400 to-primary-600 rounded-full mx-auto mb-4 flex items-center justify-center">
            <span class="text-white text-2xl font-bold">JD</span>
          </div>
          <h3 class="text-xl font-semibold text-gray-900 mb-2">John Doe</h3>
          <p class="text-primary-600 font-medium mb-3">CEO & AI Strategist</p>
          <p class="text-gray-600 text-sm">
            10+ years in AI research and business strategy. Former Google AI researcher with expertise in machine learning and neural networks.
          </p>
        </div>

        <div class="bg-white rounded-xl shadow-lg p-6 text-center">
          <div class="w-24 h-24 bg-gradient-to-br from-secondary-400 to-secondary-600 rounded-full mx-auto mb-4 flex items-center justify-center">
            <span class="text-white text-2xl font-bold">JS</span>
          </div>
          <h3 class="text-xl font-semibold text-gray-900 mb-2">Jane Smith</h3>
          <p class="text-primary-600 font-medium mb-3">CTO & Lead Engineer</p>
          <p class="text-gray-600 text-sm">
            Expert in AI implementation and system architecture. Previously led AI initiatives at Microsoft and Amazon.
          </p>
        </div>

        <div class="bg-white rounded-xl shadow-lg p-6 text-center">
          <div class="w-24 h-24 bg-gradient-to-br from-purple-400 to-purple-600 rounded-full mx-auto mb-4 flex items-center justify-center">
            <span class="text-white text-2xl font-bold">MJ</span>
          </div>
          <h3 class="text-xl font-semibold text-gray-900 mb-2">Mike Johnson</h3>
          <p class="text-primary-600 font-medium mb-3">Head of Data Science</p>
          <p class="text-gray-600 text-sm">
            Specializes in data analytics and predictive modeling. PhD in Computer Science with focus on deep learning applications.
          </p>
        </div>
      </div>

      <!-- Values Section -->
      <div class="bg-white rounded-xl shadow-lg p-8 md:p-12">
        <div class="text-center mb-12">
          <h2 class="text-3xl font-bold text-gray-900 mb-4">Our Values</h2>
          <p class="text-xl text-gray-600">The principles that guide everything we do</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
          <div class="text-center">
            <div class="w-16 h-16 bg-primary-100 rounded-lg flex items-center justify-center mx-auto mb-4">
              <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z"></path>
              </svg>
            </div>
            <h3 class="text-lg font-semibold text-gray-900 mb-2">Innovation</h3>
            <p class="text-gray-600 text-sm">Constantly pushing the boundaries of what's possible with AI technology.</p>
          </div>

          <div class="text-center">
            <div class="w-16 h-16 bg-primary-100 rounded-lg flex items-center justify-center mx-auto mb-4">
              <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z"></path>
              </svg>
            </div>
            <h3 class="text-lg font-semibold text-gray-900 mb-2">Security</h3>
            <p class="text-gray-600 text-sm">Ensuring the highest standards of data protection and privacy.</p>
          </div>

          <div class="text-center">
            <div class="w-16 h-16 bg-primary-100 rounded-lg flex items-center justify-center mx-auto mb-4">
              <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z"></path>
              </svg>
            </div>
            <h3 class="text-lg font-semibold text-gray-900 mb-2">Collaboration</h3>
            <p class="text-gray-600 text-sm">Working closely with clients to understand and solve their unique challenges.</p>
          </div>

          <div class="text-center">
            <div class="w-16 h-16 bg-primary-100 rounded-lg flex items-center justify-center mx-auto mb-4">
              <svg class="w-8 h-8 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"></path>
              </svg>
            </div>
            <h3 class="text-lg font-semibold text-gray-900 mb-2">Excellence</h3>
            <p class="text-gray-600 text-sm">Delivering exceptional results that exceed expectations every time.</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>