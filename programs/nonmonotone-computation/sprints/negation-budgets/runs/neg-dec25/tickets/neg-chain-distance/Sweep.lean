import Std

/-! Positive elimination on a first-hit list. The proof only needs
    ordered frozen values and monotonicity of the total output. -/

namespace GuardSweep

abbrev Word (K : Type) := K → Prop
variable {K : Type}
def sub (x y : Word K) := ∀ k, x k → y k
def add (x s : Word K) : Word K := fun k => x k ∨ s k
def erase (x s : Word K) : Word K := fun k => x k ∧ ¬s k
def meets (x s : Word K) := ∃ k, x k ∧ s k

inductive Rule (K : Type) where
  | accept : Word K → Rule K
  | reject : Word K → Rule K

variable (d : Prop)
def guard : List (Rule K) → Word K → Prop
  | [], _ => d
  | .accept s :: tail, x => sub s x ∨ guard tail x
  | .reject s :: tail, x => meets x s ∧ guard tail x

variable (A B G : Word K → Prop)
def value (x : Word K) := A x ∨ (B x ∧ ¬G x)

def sweep [Decidable d] : List (Rule K) → Word K → Prop
  | [], x => if d then A x else B x
  | .accept s :: tail, x => A (add x s) ∧ sweep tail x
  | .reject s :: tail, x => B (erase x s) ∨ sweep tail x

theorem sameUp (x s : Word K) (h : sub s x) : add x s = x := by
  funext k
  exact propext ⟨fun e => e.elim id (h k), Or.inl⟩

theorem sameDown (x s : Word K) (h : ¬meets x s) : erase x s = x := by
  funext k
  exact propext ⟨And.left, fun e => ⟨e, fun v => h ⟨k,e,v⟩⟩⟩

variable [Decidable d]
variable (ord : ∀ y, A y → B y)
  (mono : ∀ x y, sub x y → value A B G x → value A B G y)

include ord mono in
theorem complete (x : Word K) (hx : value A B G x) (rs : List (Rule K))
    (hi : ∀ y, sub x y → guard d rs y → G y) : sweep d A B rs x := by
  have bx : B x := hx.elim (ord _) And.left
  induction rs with
  | nil =>
    rw [sweep]
    split
    · rename_i hd
      have gx := hi x (fun _ h => h) hd
      exact hx.elim id (fun h => (h.2 gx).elim)
    · exact bx
  | cons rule tail ih =>
    cases rule with
    | accept s =>
      rw [sweep]
      have le : sub x (add x s) := fun _ h => Or.inl h
      have high := hi _ le (Or.inl (fun _ h => Or.inr h))
      exact ⟨(mono _ _ le hx).elim id (fun h => (h.2 high).elim),
             ih (fun y yx g => hi y yx (Or.inr g))⟩
    | reject s =>
      rw [sweep]
      by_cases seen : meets x s
      · obtain ⟨k, xk, sk⟩ := seen
        exact Or.inr (ih (fun y yx g => hi y yx ⟨⟨k, yx _ xk, sk⟩, g⟩))
      · rw [sameDown x s seen]
        exact Or.inl bx

include mono in
theorem sound (x : Word K) (rs : List (Rule K))
    (lo : ∀ y, sub y x → G y → guard d rs y)
    (hx : sweep d A B rs x) : value A B G x := by
  induction rs with
  | nil =>
    rw [sweep] at hx
    split at hx
    · exact Or.inl hx
    · rename_i hd
      exact Or.inr ⟨hx, fun gx => hd (lo x (fun _ h => h) gx)⟩
  | cons rule tail ih =>
    cases rule with
    | accept s =>
      rw [sweep] at hx
      by_cases active : sub s x
      · rw [sameUp x s active] at hx
        exact Or.inl hx.1
      · refine ih ?_ hx.2
        intro y yx gy
        exact (lo y yx gy).resolve_left (fun sy => active (fun k v => yx _ (sy k v)))
    | reject s =>
      rw [sweep] at hx
      rcases hx with hit | next
      · have le : sub (erase x s) x := fun _ h => h.1
        apply mono _ _ le
        refine Or.inr ⟨hit, ?_⟩
        intro high
        obtain ⟨k, hk, sk⟩ := (lo _ le high).1
        exact hk.2 sk
      · exact ih (fun y yx gy => (lo _ yx gy).2) next

theorem eliminate (rs : List (Rule K))
    (ordered : ∀ y, A y → B y)
    (increasing : ∀ x y, sub x y → value A B (guard d rs) x →
        value A B (guard d rs) y)
    (x : Word K) :
    value A B (guard d rs) x ↔ sweep d A B rs x :=
  ⟨fun h => complete d A B _ ordered increasing x h rs (fun _ _ g => g),
   sound d A B _ increasing x rs (fun _ _ g => g)⟩

end GuardSweep

#print axioms GuardSweep.eliminate
