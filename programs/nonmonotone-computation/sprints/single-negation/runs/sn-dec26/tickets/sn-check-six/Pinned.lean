import Edges

/- Check the formulas in colors.md (4) and boundary.md at the pin.
   For a link oriented from i to j, lowering both endpoints is below
   lowering i alone. The extra "down" hypotheses use this fact. -/
namespace SixPinned
open SixEdge
variable {u v i : Vertex}

def endRule (p : Link i u) := i.a ∨ p.d
def otherCenter (u v : Vertex) := v.a ∨ (v.d ∧ u.x)
def page (p : Link i u) (q : Link i v) := i.a ∨ (p.d ∧ (q.d ∨ p.a))

theorem assigned (p : Link i u) (down : p.d → i.d) (other : Prop) :
    single i.a i.d (endRule p) ∧ pair i.x u.x p.a p.d (endRule p) other := by
  refine ⟨⟨Or.inl, fun h => h.elim (spare i).2 down⟩, ?_, ?_⟩
  · exact fun ni nu _ => .inl (.inr (p.none ni nu))
  · exact fun hi _ t _ => t.resolve_left (i.one hi)

-- Center u has index 1 in the source and v has index 0.
theorem book (base : Link u v) (p : Link i u) (q : Link i v)
    (downBase : base.d → u.d) (downPage : p.d → i.d) :
    single u.a u.d (endRule base) ∧
    single v.a v.d (otherCenter u v) ∧
    single i.a i.d (page p q) ∧
    pair u.x v.x base.a base.d (endRule base) (otherCenter u v) ∧
    pair i.x u.x p.a p.d (page p q) (endRule base) ∧
    pair i.x v.x q.a q.d (page p q) (otherCenter u v) := by
  obtain ⟨su,uv⟩ := assigned base downBase (otherCenter u v)
  refine ⟨su, ⟨Or.inl, fun a => a.elim (spare v).2 And.left⟩,
    ⟨Or.inl, fun a => a.elim (spare i).2 (fun b => downPage b.1)⟩, uv, ?_, ?_⟩
  · constructor
    · exact fun ni nu high => .inl (.inr ⟨p.none ni nu, .inr high⟩)
    · exact fun hi _ t _ => (t.resolve_left (i.one hi)).1
  · constructor
    · intro ni nv _
      by_cases hu : u.x
      · exact .inr (.inr ⟨v.zero nv,hu⟩)
      · exact .inl (.inr ⟨p.none ni hu,.inl (q.none ni nv)⟩)
    · intro hi hv t c
      have hu := (c.resolve_left (v.one hv)).2
      exact (t.resolve_left (i.one hi)).2.resolve_right (p.full hi hu)

#print axioms assigned
#print axioms book
end SixPinned
