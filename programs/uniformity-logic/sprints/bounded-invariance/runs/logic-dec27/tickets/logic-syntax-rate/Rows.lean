import Std

/- Rows of an idempotent Boolean relation. The existence of a minimal
   nonempty image member and of inverses on the image are the finite
   minimum-image arguments in weights.md. -/
namespace RateRows

abbrev Row (Q : Type) := Q → Prop
abbrev Rel (Q : Type) := Q → Row Q

variable {Q U : Type}

def image (u : Rel Q) (x : Row Q) : Row Q := fun b => ∃ a, x a ∧ u a b
def sub (x y : Row Q) : Prop := ∀ a, x a → y a
def live (x : Row Q) : Prop := ∃ a, x a
def fixed (e : Rel Q) (x : Row Q) : Prop := image e x = x
def move (e u : Rel Q) (x : Row Q) : Row Q := image e (image u x)

structure Minimal (e : Rel Q) (x : Row Q) : Prop where
  closed : fixed e x
  nz : live x
  least : ∀ y, fixed e y → live y → sub y x → x = y

structure Marker (e : Rel Q) (word : U → Rel Q) : Prop where
  idem : ∀ x, fixed e (image e x)
  reach : ∀ a b, ∃ u, word u a b
  inverse : ∀ u, ∃ v, ∀ x, fixed e x →
    move e (word v) (move e (word u) x) = x ∧
    move e (word u) (move e (word v) x) = x

variable {e : Rel Q} {word : U → Rel Q} {x y : Row Q}

theorem monotone (u : Rel Q) (h : sub x y) : sub (image u x) (image u y) := by
  rintro b ⟨a, ha, hab⟩
  exact ⟨a, h a ha, hab⟩

theorem source (u : Rel Q) (h : live (image u x)) : live x := by
  obtain ⟨_, a, ha, _⟩ := h
  exact ⟨a, ha⟩

theorem row_fixed (m : Marker e word) (a : Q) : fixed e (e a) := by
  have eq : image e (fun b => b = a) = e a := by
    funext c
    simp [image]
  rw [← eq]
  exact m.idem _

theorem move_minimal (m : Marker e word) (u : U) (hx : Minimal e x) :
    Minimal e (move e (word u) x) := by
  obtain ⟨v, inv⟩ := m.inverse u
  have undo := (inv x hx.closed).1
  refine ⟨m.idem _, ?_, ?_⟩
  · have nz := hx.nz
    rw [← undo] at nz
    exact source _ (source _ nz)
  · intro z hz nz small
    have back := (inv z hz).2
    have le : sub (move e (word v) z) x := by
      have h := monotone e (monotone (word v) small)
      change sub _ (move e (word v) (move e (word u) x)) at h
      rw [undo] at h
      exact h
    rw [← back] at nz
    have eq := hx.least _ (m.idem _) (source _ (source _ nz)) le
    rw [eq]
    exact back

-- A path from any member of the source to b determines the entire
-- destination class as soon as b has a nonempty row.
theorem transported (m : Marker e word) {u : U} {a b : Q}
    (hx : Minimal e x) (ha : x a) (hab : word u a b) (hb : live (e b)) :
    move e (word u) x = e b := by
  apply (move_minimal m u hx).least _ (row_fixed m b) hb
  intro c hc
  exact ⟨b, ⟨a, ha, hab⟩, hc⟩

theorem orbit (m : Marker e word) (hx : Minimal e x) {b : Q} (hb : live (e b)) :
    Minimal e (e b) ∧ ∃ u, move e (word u) x = e b := by
  obtain ⟨a, ha⟩ := hx.nz
  obtain ⟨u, hab⟩ := m.reach a b
  have eq := transported m hx ha hab hb
  refine ⟨?_, u, eq⟩
  rw [← eq]
  exact move_minimal m u hx

theorem disjoint (m : Marker e word) (hx : Minimal e x) (hy : Minimal e y)
    {a : Q} (ax : x a) (ay : y a) : x = y := by
  have ha : image e x a := by rw [hx.closed]; exact ax
  obtain ⟨b, _, ba⟩ := ha
  obtain ⟨u, hab⟩ := m.reach a b
  have eqx := transported m hx ax hab ⟨a, ba⟩
  have eqy := transported m hy ay hab ⟨a, ba⟩
  obtain ⟨v, inv⟩ := m.inverse u
  calc
    x = move e (word v) (move e (word u) x) := (inv x hx.closed).1.symm
    _ = move e (word v) (move e (word u) y) := by rw [eqx, eqy]
    _ = y := (inv y hy.closed).1

theorem rows_same (m : Marker e word) (seed : Minimal e x)
    {a b c : Q} (ac : e a c) (bc : e b c) : e a = e b :=
  disjoint m (orbit m seed ⟨c, ac⟩).1 (orbit m seed ⟨c, bc⟩).1 ac bc

-- At a join between two copies of e the second row must be the first.
theorem join_row (m : Marker e word) (seed : Minimal e x)
    {a b c : Q} (ab : e a b) (bc : e b c) : e a = e b := by
  have ac : image e (e a) c := ⟨b, ab, bc⟩
  rw [row_fixed m a] at ac
  exact rows_same m seed ac bc

#print axioms move_minimal
#print axioms orbit
#print axioms disjoint
#print axioms rows_same
#print axioms join_row

end RateRows
