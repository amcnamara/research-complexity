import Std

namespace Promised.Switch

abbrev V := Fin 8

def f (m l : Bool) (x : V) : V :=
  if x = 0 then 2 else if x = 2 ∧ l then 4 else if x = 4 ∧ m then 3 else 0

def g (m r : Bool) (x : V) : V :=
  if x = 4 ∧ m then 2 else if x = 3 ∧ !r then 4 else 0

def answer (m l r : Bool) (x : V) :=
  x ≠ 0 ∧ ¬ (g m r (f m l x) = x ↔ f m l (g m r x) = x)

def only (m l r : Bool) (v : V) := ∀ x, answer m l r x ↔ x = v

def blue (m l r : Bool) := only m l r 2 ∨ only m l r 3

set_option maxRecDepth 16384 in
set_option maxHeartbeats 1500000 in
theorem graph (m l r : Bool) (x y : V) :
    f m l 0 = 2 ∧ g m r 0 = 0 ∧ g m r (f m l 0) = 0 ∧
    ((f m l x = y ∧ g m r y = x) ↔
     (x = 0 ∧ y = 2) ∨
     (x = 2 ∧ y = 4 ∧ m = true ∧ l = true) ∨
     (x = 4 ∧ y = 3 ∧ m = true ∧ r = false)) := by
  revert m l r x y
  decide

set_option maxRecDepth 16384 in
theorem statuses (m l r : Bool) :
    (only m l r 4 ↔ m = true ∧ l = true ∧ r = true) ∧
    (only m l r 2 ↔ m = false ∨ (l = false ∧ r = true)) ∧
    (only m l r 3 ↔ m = true ∧ l = true ∧ r = false) ∧
    ((answer m l r 2 ∧ answer m l r 3 ∧ answer m l r 4) ↔
      m = true ∧ l = false ∧ r = false) := by
  unfold only answer
  revert m l r
  decide

/-- The single-role condition forces the other neighbour to pass.
    The witness needs to be excluded only on the all-blue cases. -/
theorem one_role {I : Type} (role : I → Bool) (common other : I → Prop)
    (m l r : Bool)
    (hm : m = true ↔ ∀ i, common i)
    (hl : l = true ↔ ∀ i, role i = false → other i)
    (hr : r = true ↔ ∀ i, role i = true → other i)
    (accept : Prop) (safe : blue m l r → ¬ accept) (w : accept)
    (side : Bool) (outside : ∀ i, role i ≠ side → common i ∧ other i) :
    ∀ i, common i ∧ other i := by
  have opposite : l = true ∨ r = true := by
    cases side
    · right
      exact hr.mpr fun i h => (outside i (by simp [h])).2
    · left
      exact hl.mpr fun i h => (outside i (by simp [h])).2
  have notBlue : ¬ blue m l r := fun h => safe h w
  obtain ⟨_, b2, b3, _⟩ := statuses m l r
  unfold blue at notBlue
  rw [b2, b3] at notBlue
  have all : m = true ∧ l = true ∧ r = true := by
    clear hm hl hr w safe b2 b3
    cases m <;> cases l <;> cases r <;> simp_all
  intro i
  refine ⟨hm.mp all.1 i, ?_⟩
  cases e : role i
  · exact hl.mp all.2.1 i e
  · exact hr.mp all.2.2 i e

theorem red {I : Type} (role : I → Bool) (common other : I → Prop)
    (m l r : Bool)
    (hm : m = true ↔ ∀ i, common i)
    (hl : l = true ↔ ∀ i, role i = false → other i)
    (hr : r = true ↔ ∀ i, role i = true → other i)
    (correct : ∀ i, common i ∧ other i) : only m l r 4 := by
  exact (statuses m l r).1.mpr ⟨hm.mpr fun i => (correct i).1,
    hl.mpr fun i _ => (correct i).2, hr.mpr fun i _ => (correct i).2⟩

#print axioms graph
#print axioms statuses
#print axioms one_role
#print axioms red
end Promised.Switch
