import Std

/-! Formal producer and replacement bits are fed in as pairs.
    Target sign is s. The premise refers only to the first equal pair. -/
namespace StagedTest

def ok (s : Bool) : List (Bool × Bool) → Prop
  | [] => True
  | (p,z) :: tail => if p == z then p = s else ok s tail

def meets (s lo hi : Bool) : List (Bool × Bool) → Prop
  | [] => True
  | (p,z) :: tail =>
    let t := lo || (hi && z)
    (p = s ∨ t = s) ∧ meets s (lo || (p && t)) (t || (hi && p)) tail

theorem locked (s : Bool) (xs : List (Bool × Bool)) : meets s s s xs := by
  induction xs with
  | nil => trivial
  | cons head _ ih =>
    rcases head with ⟨p,z⟩
    cases s <;> simp_all [meets]

theorem normalize (s : Bool) (xs : List (Bool × Bool)) (h : ok s xs) :
    meets s false true xs := by
  induction xs with
  | nil => trivial
  | cons head rest ih =>
    rcases head with ⟨p,z⟩
    have l := locked s rest
    cases s <;> cases p <;> cases z <;> simp_all [ok, meets]

theorem sufficient (s : Bool) (xs : List (Bool × Bool))
    (h : ∀ x ∈ xs, x.1 = s ∨ x.2 = s) : ok s xs := by
  induction xs with
  | nil => trivial
  | cons head rest ih =>
    rcases head with ⟨p,z⟩
    have ht := ih (fun x hx => h x (List.mem_cons_of_mem _ hx))
    have hh := h (p,z) (by simp)
    cases s <;> cases p <;> cases z <;> simp_all [ok]

#print axioms locked
#print axioms normalize
#print axioms sufficient
end StagedTest
