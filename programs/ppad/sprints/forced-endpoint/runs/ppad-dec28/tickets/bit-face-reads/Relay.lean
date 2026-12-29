import Std

/- A Boolean signal carried down an induced path of inverse rows.
   'separate' asks for independent realization of the running signal
   and the rows strictly beyond the present one. -/
namespace FaceRelay

variable {Y : Type}

def agree (rows : List (Y → Bool)) (x y : Y) :=
  ∀ r ∈ rows, r x = r y

def determines (rows : List (Y → Bool)) (f : Y → Bool) :=
  ∀ x y, agree rows x y → f x = f y

def residual (f r : Y → Bool) : Y → Bool := fun x => xor (f x) (r x)

def separate : (Y → Bool) → List (Y → Bool) → Prop
  | _, [] => True
  | f, r :: rs =>
    (∀ x y, ∃ z, f z = f x ∧ agree rs z y) ∧ separate (residual f r) rs

def parity (x : Y) : List (Y → Bool) → Bool
  | [] => false
  | r :: rs => xor (r x) (parity x rs)

/-- The first row must distinguish two signal values even after
    fixing all later row values. Its XOR with the signal is then
    determined by those later values. -/
theorem one_step {r f : Y → Bool} {rs : List (Y → Bool)}
    (h : determines (r :: rs) f) (sep : separate f (r :: rs))
    {u v : Y} (different : f u ≠ f v) : determines rs (residual f r) := by
  intro x y tail
  have same : ∀ z w, agree rs z w → r z = r w → f z = f w := by
    intro z w eq e
    apply h z w
    intro p hp
    rcases List.mem_cons.mp hp with rfl | rest
    · exact e
    · exact eq p rest
  have other : ∃ z, f z ≠ f x ∧ agree rs z x := by
    by_cases e : f u = f x
    · obtain ⟨z, a, b⟩ := sep.1 v x
      exact ⟨z, fun hz => different (e.trans (hz.symm.trans a)), b⟩
    · obtain ⟨z, a, b⟩ := sep.1 u x
      exact ⟨z, fun hz => e (a.symm.trans hz), b⟩
  obtain ⟨z, ne, az⟩ := other
  have zy : agree rs z y := fun p hp => (az p hp).trans (tail p hp)
  have a := same x y tail
  have b := same z x az
  have c := same z y zy
  unfold residual
  revert a b c ne
  generalize r x = rx, r y = ry, r z = rz, f x = fx, f y = fy, f z = fz
  cases rx <;> cases ry <;> cases rz <;> cases fx <;> cases fy <;> cases fz <;> decide

/-- A pair witnessing the essential last row suffices. -/
theorem linear (rows : List (Y → Bool)) (f : Y → Bool)
    (h : determines rows f) (sep : separate f rows)
    (u v : Y) (ne : f u ≠ f v) (early : agree rows.dropLast u v) :
    ∃ c, ∀ x, f x = xor (parity x rows) c := by
  induction rows generalizing f with
  | nil => exact (ne (h u v (by simp [agree]))).elim
  | cons r rs ih =>
    have next : determines rs (residual f r) := one_step h sep ne
    have rest : ∃ c, ∀ x, residual f r x = xor (parity x rs) c := by
      cases rs with
      | nil =>
        refine ⟨residual f r u, ?_⟩
        intro x
        have e := next x u (by simp [agree])
        simpa [parity] using e
      | cons q qs =>
        have equal : r u = r v := early r (by simp)
        have hn : residual f r u ≠ residual f r v := by
          simp [residual, equal, ne]
        have tail : agree (q :: qs).dropLast u v := by
          intro p hp
          exact early p (by simp only [List.dropLast_cons_of_ne_nil (List.cons_ne_nil q qs)]
                            exact List.mem_cons_of_mem _ hp)
        exact ih _ next sep.2 hn tail
    obtain ⟨c, hc⟩ := rest
    refine ⟨c, ?_⟩
    intro x
    have e := hc x
    unfold residual at e
    simp only [parity]
    revert e
    generalize f x = a, r x = b, parity x rs = d
    cases a <;> cases b <;> cases c <;> cases d <;> decide

#print axioms one_step
#print axioms linear
end FaceRelay
