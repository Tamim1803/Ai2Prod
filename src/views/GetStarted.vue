<script setup lang="ts">
import { ref } from 'vue'
import { useToast } from 'vue-toastification'
import axios from 'axios'

const toast = useToast()

const form = ref({
  name: '',
  email: '',
  company: '',
  phone: '',
  project_type: '',
  budget: '',
  timeline: '',
  description: ''
})

const isSubmitting = ref(false)

const submitForm = async () => {
  if (!form.value.name || !form.value.email || !form.value.description) {
    toast.error('Please fill in all required fields')
    return
  }

  isSubmitting.value = true
  
  try {
    await axios.post('http://localhost:8000/api/get-started', form.value)
    toast.success('Your request has been submitted successfully! We\'ll contact you soon.')
    
    // Reset form
    form.value = {
      name: '',
      email: '',
      company: '',
      phone: '',
      project_type: '',
      budget: '',
      timeline: '',
      description: ''
    }
  } catch (error) {
    toast.error('There was an error submitting your request. Please try again.')
  } finally {
    isSubmitting.value = false
  }
}
</script>

<template>
  <div class="min-h-screen bg-gray-50 py-12">
    <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
      <!-- Header -->
      <div class="text-center mb-12">
        <h1 class="text-4xl md:text-5xl font-bold text-gray-900 mb-4">
          Get Started with AI
        </h1>
        <p class="text-xl text-gray-600 max-w-3xl mx-auto">
          Tell us about your project and we'll help you build the perfect AI solution for your business
        </p>
      </div>

      <!-- Form -->
      <div class="bg-white rounded-xl shadow-lg p-8 md:p-12">
        <form @submit.prevent="submitForm" class="space-y-6">
          <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <label for="name" class="block text-sm font-medium text-gray-700 mb-2">
                Full Name *
              </label>
              <input
                id="name"
                v-model="form.name"
                type="text"
                required
                class="form-input"
                placeholder="John Doe"
              />
            </div>
            
            <div>
              <label for="email" class="block text-sm font-medium text-gray-700 mb-2">
                Email Address *
              </label>
              <input
                id="email"
                v-model="form.email"
                type="email"
                required
                class="form-input"
                placeholder="john@example.com"
              />
            </div>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <label for="company" class="block text-sm font-medium text-gray-700 mb-2">
                Company Name
              </label>
              <input
                id="company"
                v-model="form.company"
                type="text"
                class="form-input"
                placeholder="Your Company"
              />
            </div>
            
            <div>
              <label for="phone" class="block text-sm font-medium text-gray-700 mb-2">
                Phone Number
              </label>
              <input
                id="phone"
                v-model="form.phone"
                type="tel"
                class="form-input"
                placeholder="+1 (555) 123-4567"
              />
            </div>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <label for="project_type" class="block text-sm font-medium text-gray-700 mb-2">
                Project Type
              </label>
              <select
                id="project_type"
                v-model="form.project_type"
                class="form-input"
              >
                <option value="">Select a project type</option>
                <option value="chatbot">AI Chatbot</option>
                <option value="automation">Process Automation</option>
                <option value="analytics">Data Analytics</option>
                <option value="computer_vision">Computer Vision</option>
                <option value="nlp">Natural Language Processing</option>
                <option value="custom">Custom AI Solution</option>
              </select>
            </div>
            
            <div>
              <label for="budget" class="block text-sm font-medium text-gray-700 mb-2">
                Budget Range
              </label>
              <select
                id="budget"
                v-model="form.budget"
                class="form-input"
              >
                <option value="">Select budget range</option>
                <option value="5k-25k">$5,000 - $25,000</option>
                <option value="25k-50k">$25,000 - $50,000</option>
                <option value="50k-100k">$50,000 - $100,000</option>
                <option value="100k+">$100,000+</option>
              </select>
            </div>
          </div>

          <div>
            <label for="timeline" class="block text-sm font-medium text-gray-700 mb-2">
              Project Timeline
            </label>
            <select
              id="timeline"
              v-model="form.timeline"
              class="form-input"
            >
              <option value="">Select timeline</option>
              <option value="1-3 months">1-3 months</option>
              <option value="3-6 months">3-6 months</option>
              <option value="6-12 months">6-12 months</option>
              <option value="12+ months">12+ months</option>
            </select>
          </div>

          <div>
            <label for="description" class="block text-sm font-medium text-gray-700 mb-2">
              Project Description *
            </label>
            <textarea
              id="description"
              v-model="form.description"
              required
              rows="5"
              class="form-textarea"
              placeholder="Describe your project requirements, goals, and any specific challenges you're facing..."
            ></textarea>
          </div>

          <div class="text-center">
            <button
              type="submit"
              :disabled="isSubmitting"
              class="btn-primary text-lg px-12 py-4 disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {{ isSubmitting ? 'Submitting...' : 'Submit Request' }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>