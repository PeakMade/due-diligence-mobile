
from flask import Blueprint, render_template, request, redirect, url_for, send_file
from .models import db, Location, Section, Entry
from datetime import datetime
import io


main = Blueprint('main', __name__)

# API: Serve entry photo for display
@main.route('/entry/<int:entry_id>/photo/view')
def view_entry_photo(entry_id):
    entry = Entry.query.get_or_404(entry_id)
    if not entry.photo:
        # Return a 1x1 transparent PNG if no photo
        return send_file(io.BytesIO(b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89\x00\x00\x00\x0bIDATx\x9cc\x00\x01\x00\x00\x05\x00\x01\x0d\n\x2d\xb4\x00\x00\x00\x00IEND\xaeB`\x82'), mimetype='image/png')
    return send_file(io.BytesIO(entry.photo), mimetype='image/jpeg')

section_names = ['Computers', 'Printers']  # Add more as needed

@main.route('/')
def home():
    locations = Location.query.all()
    return render_template('home.html', locations=locations)

@main.route('/location/add', methods=['GET', 'POST'])
def add_location():
    if request.method == 'POST':
        name = request.form['name']
        street = request.form['street']
        city = request.form['city']
        state = request.form['state']
        zip_code = request.form['zip']
        ownership_group = request.form['ownership_group']
        date_of_collection_str = request.form['date_of_collection']
        from datetime import datetime as dt
        date_of_collection = dt.strptime(date_of_collection_str, "%Y-%m-%d").date()
        location = Location(
            name=name, street=street, city=city, state=state, zip=zip_code,
            ownership_group=ownership_group, date_of_collection=date_of_collection
        )
        db.session.add(location)
        db.session.commit()
        # Add default sections
        for section_name in section_names:
            section = Section(name=section_name, location_id=location.id)
            db.session.add(section)
        db.session.commit()
        return redirect(url_for('main.location_detail', location_id=location.id))
    return render_template('add_location.html')

@main.route('/location/<int:location_id>')
def location_detail(location_id):
    location = Location.query.get_or_404(location_id)
    return render_template('location_detail.html', location=location)

# API: Get entries for a section (AJAX)
@main.route('/section/<int:section_id>/entries')
def get_section_entries(section_id):
    section = Section.query.get_or_404(section_id)
    entries = [
        {
            'id': entry.id,
            'data': entry.data,
            'photo': bool(entry.photo)  # True if photo exists
        }
        for entry in section.entries
    ]
    return {'entries': entries}

# API: Add entry to section (AJAX)
@main.route('/section/<int:section_id>/entry/add', methods=['POST'])
def add_section_entry(section_id):
    section = Section.query.get_or_404(section_id)
    entry_data = request.json.get('data', {})
    entry = Entry(section_id=section.id, data=entry_data)
    db.session.add(entry)
    db.session.commit()
    return {'success': True, 'entry_id': entry.id}

# API: Delete entry (AJAX)
@main.route('/entry/<int:entry_id>/delete', methods=['POST'])
def delete_entry(entry_id):
    entry = Entry.query.get_or_404(entry_id)
    db.session.delete(entry)
    db.session.commit()
    return {'success': True}

# API: Upload photo for entry (AJAX)
@main.route('/entry/<int:entry_id>/photo', methods=['POST'])
def upload_entry_photo(entry_id):
    entry = Entry.query.get_or_404(entry_id)
    if 'photo' not in request.files:
        return {'success': False, 'error': 'No photo uploaded'}, 400
    photo = request.files['photo'].read()
    entry.photo = photo
    db.session.commit()
    return {'success': True}

# API: Edit entry (AJAX)
@main.route('/entry/<int:entry_id>/edit', methods=['POST'])
def edit_entry(entry_id):
    entry = Entry.query.get_or_404(entry_id)
    entry_data = request.json.get('data', {})
    entry.data = entry_data
    db.session.commit()
    return {'success': True}
