import Std

/-!
The missing-graph block of live.md. Each shore is enumerated by the same
duplicate-free list. A matching is an injection from one shore to the other.
The right shore is independent. List cost even charges duplicate edges.
-/
namespace LiveBlock

variable {V : Type}

def Safe (vs : List V) (left : List (V × V)) (rows : V → List V) : Prop :=
  ∀ X Y : List V, X.Nodup → Y.Nodup →
    (∀ a b, (a, b) ∈ left → a ∈ X → b ∉ X) →
    (∀ a, a ∈ X → ∀ b, b ∈ rows a → b ∉ Y) →
    X.length + Y.length ≤ vs.length

def Matching (edges : V → V → Prop) : Prop :=
  ∃ f : V → V, (∀ i, edges i (f i)) ∧ (∀ i j, f i = f j → i = j)

def cost (rows : V → List V) (vs : List V) :=
  (vs.map fun i => (rows i).length).sum

private theorem length_bound (xs ys : List V) (hx : xs.Nodup)
    (sub : ∀ x, x ∈ xs → x ∈ ys) : xs.length ≤ ys.length := by
  classical
  induction xs generalizing ys with
  | nil => simp
  | cons a xs ih =>
    obtain ⟨ha, hn⟩ := List.nodup_cons.mp hx
    have h := sub a (by simp)
    have small := ih (ys.erase a) hn (by
      intro b hb
      exact (List.mem_erase_of_ne (by rintro rfl; exact ha hb)).mpr
        (sub b (by simp [hb])))
    rw [List.length_erase_of_mem h] at small
    have := List.length_pos_of_mem h
    simp only [List.length_cons]
    omega

private theorem row_exists (vs : List V) (nd : vs.Nodup)
    (left : List (V × V)) (rows : V → List V)
    (simple : ∀ a b, (a, b) ∈ left → a ≠ b)
    (ok : Safe vs left rows) (a : V) : 0 < (rows a).length := by
  cases he : rows a with
  | cons => simp
  | nil =>
    have h := ok [a] vs (by simp) nd (by
      intro i j hij hi hj
      simp only [List.mem_singleton] at hi hj
      exact simple i j hij (hi.trans hj.symm)) (by
      intro i hi
      obtain rfl : i = a := by simpa using hi
      simp [he])
    simp at h
    omega

private theorem charge (rows : V → List V) (pos : ∀ i, 0 < (rows i).length)
    (vs : List V) :
    vs.length ≤ cost rows vs ∧
    (cost rows vs ≤ vs.length → ∀ i, i ∈ vs → (rows i).length = 1) := by
  induction vs with
  | nil => simp [cost]
  | cons a vs ih =>
    have h := pos a
    obtain ⟨bound, tight⟩ := ih
    have e : cost rows (a :: vs) = (rows a).length + cost rows vs := by
      simp [cost]
    rw [e, List.length_cons]
    refine ⟨by omega, ?_⟩
    intro le i hi
    rcases List.mem_cons.mp hi with rfl | inside
    · omega
    · exact tight (by omega) i inside

theorem lower (vs : List V) (nd : vs.Nodup)
    (left : List (V × V)) (rows : V → List V)
    (simple : ∀ a b, (a, b) ∈ left → a ≠ b)
    (ok : Safe vs left rows) : vs.length ≤ cost rows vs + left.length := by
  have := (charge rows (row_exists vs nd left rows simple ok) vs).1
  omega

theorem tight_iff (vs : List V) (nd : vs.Nodup) (allV : ∀ a, a ∈ vs)
    (edges : V → V → Prop) :
    (∃ (left : List (V × V)) (rows : V → List V),
      (∀ a b, (a, b) ∈ left → a ≠ b) ∧
      (∀ i j, j ∈ rows i → edges i j) ∧ Safe vs left rows ∧
      cost rows vs + left.length = vs.length) ↔ Matching edges := by
  classical
  constructor
  · rintro ⟨left, rows, simple, sub, ok, total⟩
    obtain ⟨bound, tight⟩ := charge rows (row_exists vs nd left rows simple ok) vs
    have empty := List.length_eq_zero_iff.mp (show left.length = 0 by omega)
    have one : ∀ i, ∃ j, rows i = [j] :=
      fun i => List.length_eq_one_iff.mp (tight (by omega) i (allV i))
    let f := fun i => Classical.choose (one i)
    have cert : ∀ i, rows i = [f i] := fun i => Classical.choose_spec (one i)
    refine ⟨f, fun i => sub i (f i) (by simp [cert]), ?_⟩
    intro i j eq
    by_cases same : i = j
    · exact same
    have bad := ok [i, j] (vs.erase (f j)) (by simp [same]) (nd.erase _) (by
      simp [empty]) (by
      intro a ha b hb
      simp only [cert, List.mem_singleton] at hb
      rw [hb]
      rcases List.mem_cons.mp ha with rfl | ha
      · rw [eq]
        exact nd.not_mem_erase
      · obtain rfl : a = j := by simpa using ha
        exact nd.not_mem_erase)
    rw [List.length_erase_of_mem (allV _)] at bad
    simp only [List.length_cons, List.length_nil] at bad
    omega
  · rintro ⟨f, sub, inj⟩
    refine ⟨[], fun i => [f i], by simp, ?_, ?_, ?_⟩
    · intro i j hj
      obtain rfl : j = f i := by simpa using hj
      exact sub i
    · intro X Y nx ny _ avoid
      have dis : (X.map f ++ Y).Nodup := by
        apply List.pairwise_append.mpr
        refine ⟨List.Pairwise.map f (fun i j h eq => h (inj i j eq)) nx, ny, ?_⟩
        intro a ha b hb eq
        obtain ⟨i, hi, rfl⟩ := List.mem_map.mp ha
        exact avoid i hi b (by simp [eq]) hb
      simpa using length_bound _ vs dis (fun a _ => allV a)
    · suffices ∀ l : List V, cost (fun i => [f i]) l = l.length by simp [this]
      intro l
      induction l with
      | nil => rfl
      | cons _ _ ih =>
        simp only [cost, List.map_cons, List.sum_cons, List.length_cons, List.length_nil] at *
        omega

/-- The distinguished right vertex sees every row. The distinguished
left vertex sees that column only. -/
def augmented (g : V → V → Prop) : Option V → Option V → Prop
  | _, none => True
  | none, some _ => False
  | some i, some j => g i j

theorem dummy (g : V → V → Prop) : Matching (augmented g) ↔ Matching g := by
  constructor
  · rintro ⟨f, sub, inj⟩
    have pin : f none = none := by
      have h := sub none
      cases e : f none <;> simp_all [augmented]
    have real : ∀ i, ∃ j, f (some i) = some j := by
      intro i
      cases e : f (some i) with
      | some j => exact ⟨j, rfl⟩
      | none => cases inj _ _ (e.trans pin.symm)
    let h := fun i => Classical.choose (real i)
    have cert : ∀ i, f (some i) = some (h i) := fun i => Classical.choose_spec (real i)
    refine ⟨h, fun i => ?_, fun i j eq => ?_⟩
    · have hi := sub (some i)
      rw [cert] at hi
      exact hi
    · exact Option.some.inj (inj _ _ (by rw [cert i, cert j, eq]))
  · rintro ⟨f, sub, inj⟩
    refine ⟨Option.map f, ?_, ?_⟩
    · intro i
      cases i with
      | none => exact True.intro
      | some i => exact sub i
    · intro i j eq
      cases i <;> cases j <;> simp_all
      exact inj _ _ eq

#print axioms lower
#print axioms tight_iff
#print axioms dummy

end LiveBlock
