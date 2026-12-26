import Std

/-! Lists keep the newest response at the head. A replay evaluates each
    observation on the *named* older history. No new response depends on a
    recomputed one. The finite construction stops after a fixed number of bits. -/
namespace PointerBits

variable {X : Type} (ask : X → List Bool → Bool) (x : X)

def path : Nat → List Bool
  | 0 => []
  | k+1 => ask x (path k) :: path k

def replay : List Bool → List Bool
  | [] => []
  | _ :: h => ask x h :: replay h

def send (h : List Bool) := ask x h :: replay ask x h

@[simp] theorem length_path (k : Nat) : (path ask x k).length = k := by
  induction k with
  | zero => rfl
  | succ k ih => simp [path, ih]

@[simp] theorem onPath (k : Nat) : replay ask x (path ask x k) = path ask x k := by
  induction k with
  | zero => rfl
  | succ k ih => simp [path, replay, ih]

theorem fixed (h : List Bool) :
    replay ask x h = h ↔ h = path ask x h.length := by
  constructor
  · induction h with
    | nil => intro; rfl
    | cons a h ih =>
      intro e
      rw [replay, List.cons.injEq] at e
      have u := ih e.2
      rw [List.length_cons, path, ← u, e.1]
  · intro e
    conv => lhs; arg 3; rw [e]
    rw [onPath, ← e]

/-- The proposed successor has to report this exact predecessor. -/
theorem edgeIff (h v : List Bool) :
    v = send ask x h ∧ v.tail = h ↔
    h = path ask x h.length ∧ v = path ask x (h.length + 1) := by
  constructor
  · rintro ⟨rfl, e⟩
    change replay ask x h = h at e
    have eq := (fixed ask x h).mp e
    refine ⟨eq, ?_⟩
    rw [send, e, path, ← eq]
  · rintro ⟨e, rfl⟩
    rw [path, ← e, send, (fixed ask x h).mpr e]
    exact ⟨rfl, rfl⟩

theorem incoming (v : List Bool) :
    (∃ h, v = send ask x h ∧ v.tail = h) ↔
    v ≠ [] ∧ v = path ask x v.length := by
  constructor
  · rintro ⟨h, e⟩
    have u := ((edgeIff ask x h v).mp e).2
    rw [u, length_path]
    exact ⟨by simp [path], rfl⟩
  · rintro ⟨ne, e⟩
    cases v with
    | nil => exact False.elim (ne rfl)
    | cons b h =>
      refine ⟨path ask x h.length, (edgeIff ask x _ _).mpr ?_⟩
      rw [length_path]
      exact ⟨rfl, e⟩

#print axioms length_path
#print axioms onPath
#print axioms fixed
#print axioms edgeIff
#print axioms incoming

end PointerBits
