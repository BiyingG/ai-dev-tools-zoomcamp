# from django.test import TestCase

# Create your tests here.
# todoapp/tests.py
from django.test import TestCase, Client
from django.urls import reverse
from .models import Todo
from datetime import date

class TodoModelTest(TestCase):
    
    def test_create_todo(self):
        todo = Todo.objects.create(
            title="Test TODO",
            description="Test description"
        )
        self.assertEqual(todo.title, "Test TODO")
        self.assertEqual(todo.description, "Test description")
        self.assertFalse(todo.is_resolved)
    
    def test_todo_str(self):
        todo = Todo.objects.create(title="Test TODO")
        self.assertEqual(str(todo), "Test TODO")
    
    def test_todo_with_due_date(self):
        todo = Todo.objects.create(
            title="Test TODO",
            due_date=date(2025, 12, 31)
        )
        self.assertEqual(todo.due_date, date(2025, 12, 31))


class TodoViewTest(TestCase):
    
    def setUp(self):
        self.client = Client()
        self.todo = Todo.objects.create(
            title="Test TODO",
            description="Test description"
        )
    
    def test_todo_list_view(self):
        response = self.client.get(reverse('todo_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test TODO")
    
    def test_todo_create_view_get(self):
        response = self.client.get(reverse('todo_create'))
        self.assertEqual(response.status_code, 200)
    
    def test_todo_create_view_post(self):
        response = self.client.post(reverse('todo_create'), {
            'title': 'New TODO',
            'description': 'New description',
            'due_date': '2025-12-31'
        })
        self.assertEqual(response.status_code, 302)  # Redirect after creation
        self.assertTrue(Todo.objects.filter(title='New TODO').exists())
    
    def test_todo_edit_view_get(self):
        response = self.client.get(reverse('todo_edit', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test TODO")
    
    def test_todo_edit_view_post(self):
        response = self.client.post(reverse('todo_edit', args=[self.todo.pk]), {
            'title': 'Updated TODO',
            'description': 'Updated description',
            'due_date': ''
        })
        self.assertEqual(response.status_code, 302)
        self.todo.refresh_from_db()
        self.assertEqual(self.todo.title, 'Updated TODO')
    
    def test_todo_delete_view_get(self):
        response = self.client.get(reverse('todo_delete', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 200)
    
    def test_todo_delete_view_post(self):
        todo_id = self.todo.pk
        response = self.client.post(reverse('todo_delete', args=[todo_id]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Todo.objects.filter(pk=todo_id).exists())
    
    def test_todo_toggle_resolved(self):
        self.assertFalse(self.todo.is_resolved)
        response = self.client.post(reverse('todo_toggle_resolved', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 302)
        self.todo.refresh_from_db()
        self.assertTrue(self.todo.is_resolved)
        
        # Toggle back
        response = self.client.post(reverse('todo_toggle_resolved', args=[self.todo.pk]))
        self.todo.refresh_from_db()
        self.assertFalse(self.todo.is_resolved)


class TodoURLTest(TestCase):
    
    def setUp(self):
        self.todo = Todo.objects.create(title="Test TODO")
    
    def test_todo_list_url_resolves(self):
        url = reverse('todo_list')
        self.assertEqual(url, '/')
    
    def test_todo_create_url_resolves(self):
        url = reverse('todo_create')
        self.assertEqual(url, '/create/')
    
    def test_todo_edit_url_resolves(self):
        url = reverse('todo_edit', args=[self.todo.pk])
        self.assertEqual(url, f'/edit/{self.todo.pk}/')
    
    def test_todo_delete_url_resolves(self):
        url = reverse('todo_delete', args=[self.todo.pk])
        self.assertEqual(url, f'/delete/{self.todo.pk}/')
    
    def test_todo_toggle_url_resolves(self):
        url = reverse('todo_toggle_resolved', args=[self.todo.pk])
        self.assertEqual(url, f'/toggle/{self.todo.pk}/')