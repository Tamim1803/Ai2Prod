<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useToast } from 'vue-toastification'
import axios from 'axios'

const toast = useToast()

const activeTab = ref('contacts')
const contacts = ref([])
const getStartedRequests = ref([])
const isLoading = ref(false)

const fetchContacts = async () => {
  try {
    const response = await axios.get('http://localhost:8000/api/admin/contacts')
    contacts.value = response.data
  } catch (error) {
    toast.error('Failed to fetch contacts')
  }
}

const fetchGetStartedRequests = async () => {
  try {
    const response = await axios.get('http://localhost:8000/api/admin/get-started')
    getStartedRequests.value = response.data
  } catch (error) {
    toast.error('Failed to fetch get started requests')
  }
}

const deleteContact = async (id: number) => {
  if (!confirm('Are you sure you want to delete this contact?')) return
  
  try {
    await axios.delete(`http://localhost:8000/api/admin/contacts/${id}`)
    toast.success('Contact deleted successfully')
    fetchContacts()
  } catch (error) {
    toast.error('Failed to delete contact')
  }
}

const deleteGetStartedRequest = async (id: number) => {
  if (!confirm('Are you sure you want to delete this request?')) return
  
  try {
    await axios.delete(`http://localhost:8000/api/admin/get-started/${id}`)
    toast.success('Request deleted successfully')
    fetchGetStartedRequests()
  } catch (error) {
    toast.error('Failed to delete request')
  }
}

onMounted(() => {
  fetchContacts()
  fetchGetStartedRequests()
})
</script>

<template>
  <div class="min-h-screen bg-gray-50 py-8">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="mb-8">
        <h1 class="text-3xl font-bold text-gray-900">Admin Dashboard</h1>
        <p class="text-gray-600 mt-2">Manage contact messages and get started requests</p>
      </div>

      <!-- Tabs -->
      <div class="mb-8">
        <nav class="flex space-x-8">
          <button
            @click="activeTab = 'contacts'"
            :class="[
              'py-2 px-1 border-b-2 font-medium text-sm',
              activeTab === 'contacts'
                ? 'border-primary-500 text-primary-600'
                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
            ]"
          >
            Contact Messages ({{ contacts.length }})
          </button>
          <button
            @click="activeTab = 'get-started'"
            :class="[
              'py-2 px-1 border-b-2 font-medium text-sm',
              activeTab === 'get-started'
                ? 'border-primary-500 text-primary-600'
                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
            ]"
          >
            Get Started Requests ({{ getStartedRequests.length }})
          </button>
        </nav>
      </div>

      <!-- Contact Messages Tab -->
      <div v-if="activeTab === 'contacts'" class="space-y-6">
        <div v-if="contacts.length === 0" class="text-center py-12">
          <p class="text-gray-500 text-lg">No contact messages yet</p>
        </div>
        
        <div v-for="contact in contacts" :key="contact.id" class="bg-white rounded-lg shadow-md p-6">
          <div class="flex justify-between items-start mb-4">
            <div>
              <h3 class="text-lg font-semibold text-gray-900">{{ contact.name }}</h3>
              <p class="text-gray-600">{{ contact.email }}</p>
              <p class="text-sm text-gray-500">
                Submitted: {{ new Date(contact.created_at).toLocaleDateString() }}
              </p>
            </div>
            <button
              @click="deleteContact(contact.id)"
              class="text-red-600 hover:text-red-800 p-2"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path>
              </svg>
            </button>
          </div>
          
          <div v-if="contact.subject" class="mb-2">
            <span class="font-medium text-gray-700">Subject:</span>
            <span class="text-gray-600 ml-2">{{ contact.subject }}</span>
          </div>
          
          <div>
            <span class="font-medium text-gray-700">Message:</span>
            <p class="text-gray-600 mt-1">{{ contact.message }}</p>
          </div>
        </div>
      </div>

      <!-- Get Started Requests Tab -->
      <div v-if="activeTab === 'get-started'" class="space-y-6">
        <div v-if="getStartedRequests.length === 0" class="text-center py-12">
          <p class="text-gray-500 text-lg">No get started requests yet</p>
        </div>
        
        <div v-for="request in getStartedRequests" :key="request.id" class="bg-white rounded-lg shadow-md p-6">
          <div class="flex justify-between items-start mb-4">
            <div>
              <h3 class="text-lg font-semibold text-gray-900">{{ request.name }}</h3>
              <p class="text-gray-600">{{ request.email }}</p>
              <p class="text-sm text-gray-500">
                Submitted: {{ new Date(request.created_at).toLocaleDateString() }}
              </p>
            </div>
            <button
              @click="deleteGetStartedRequest(request.id)"
              class="text-red-600 hover:text-red-800 p-2"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path>
              </svg>
            </button>
          </div>
          
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
            <div v-if="request.company">
              <span class="font-medium text-gray-700">Company:</span>
              <span class="text-gray-600 ml-2">{{ request.company }}</span>
            </div>
            <div v-if="request.phone">
              <span class="font-medium text-gray-700">Phone:</span>
              <span class="text-gray-600 ml-2">{{ request.phone }}</span>
            </div>
            <div v-if="request.project_type">
              <span class="font-medium text-gray-700">Project Type:</span>
              <span class="text-gray-600 ml-2">{{ request.project_type }}</span>
            </div>
            <div v-if="request.budget">
              <span class="font-medium text-gray-700">Budget:</span>
              <span class="text-gray-600 ml-2">${{ request.budget }}</span>
            </div>
            <div v-if="request.timeline">
              <span class="font-medium text-gray-700">Timeline:</span>
              <span class="text-gray-600 ml-2">{{ request.timeline }}</span>
            </div>
          </div>
          
          <div>
            <span class="font-medium text-gray-700">Project Description:</span>
            <p class="text-gray-600 mt-1">{{ request.description }}</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>