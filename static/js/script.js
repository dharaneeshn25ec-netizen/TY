// Get the modal element
const modal = document.getElementById('editModal');
const editForm = document.getElementById('editForm');

// Open edit modal
function editStudent(id, name, age) {
    document.getElementById('editId').value = id;
    document.getElementById('editName').value = name;
    document.getElementById('editAge').value = age;
    
    // Set the form action to the update route
    editForm.action = `/update/${id}`;
    
    modal.style.display = 'block';
}

// Close modal
function closeModal() {
    modal.style.display = 'none';
}

// Delete student with confirmation
function deleteStudent(id, name) {
    if (confirm(`Are you sure you want to delete "${name}"?`)) {
        window.location.href = `/delete/${id}`;
    }
}

// Close modal when clicking outside of it
window.onclick = function(event) {
    if (event.target == modal) {
        closeModal();
    }
}

// Close modal when pressing Escape key
document.addEventListener('keydown', function(event) {
    if (event.key === 'Escape') {
        closeModal();
    }
});
