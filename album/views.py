from django.views.generic import ListView, DetailView
from .models import Team

class TeamListView(ListView):
    model = Team
    template_name = 'album/team_list.html'
    context_object_name = 'teams'

# También te servirá dejar lista la de detalle para después
class TeamDetailView(DetailView):
    model = Team
    template_name = 'album/team_detail.html'
    context_object_name = 'team'