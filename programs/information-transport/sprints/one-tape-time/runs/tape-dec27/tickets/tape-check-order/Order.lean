import Std

/- Two steps of the independent check. The small-frequency map is over
   integer representatives, reduced modulo k only in its conclusion.
   The label count below is for arbitrary lists and permutations. -/
namespace OrderReview

def low (k x y : Int) : Prop :=
  -k ≤ 8*x ∧ 8*x ≤ k ∧ -k ≤ 8*y ∧ 8*y ≤ k ∧ (x ≠ 0 ∨ y ≠ 0)

-- Assign both diagonal rays to the horizontal cone.
def branch (x y : Int) (s : Bool) : Int × Int :=
  if (-x ≤ y ∧ y ≤ x) ∨ (x ≤ y ∧ y ≤ -x) then
    (x, if s then y+2*x else y-2*x)
  else
    (if s then x+2*y else x-2*y, y)

def centered (k a : Int) : Prop := -k < 2*a ∧ 2*a < k

theorem small_image {k x y : Int} (s : Bool) (h : low k x y) :
    centered k (branch x y s).1 ∧ centered k (branch x y s).2 := by
  unfold low at h
  cases s <;> simp [branch, centered] <;> split <;> simp <;> omega

theorem centered_mod {k a b : Int} (ha : centered k a) (hb : centered k b)
    (e : a % k = b % k) : a = b := by
  have canon (x : Int) (h : centered k x) : x % k = if x < 0 then x+k else x := by
    unfold centered at h
    split
    · rw [← Int.add_emod_self (a := x) (b := k)]
      exact Int.emod_eq_of_lt (by omega) (by omega)
    · exact Int.emod_eq_of_lt (by omega) (by omega)
  rw [canon a ha, canon b hb] at e
  unfold centered at ha hb
  split at e <;> split at e <;> omega

theorem two_images {k x y u v : Int} {s t : Bool}
    (h : low k x y) (j : low k u v)
    (e₁ : (branch x y s).1 % k = (branch u v t).1 % k)
    (e₂ : (branch x y s).2 % k = (branch u v t).2 % k) :
    x = u ∧ y = v ∧ s = t := by
  have eq : branch x y s = branch u v t :=
    Prod.ext (centered_mod (small_image s h).1 (small_image t j).1 e₁)
      (centered_mod (small_image s h).2 (small_image t j).2 e₂)
  clear e₁ e₂
  have hn := h.2.2.2.2
  have jn := j.2.2.2.2
  clear h j
  cases s <;> cases t <;> simp [branch] at eq ⊢ <;>
    split at eq <;> split at eq <;> simp only [Prod.mk.injEq] at eq <;> omega

#print axioms two_images

variable {ι α : Type} [DecidableEq α]
def sep (a b : α) : Nat := if a = b then 0 else 1

theorem tri (a b c : α) : sep a c ≤ sep a b + sep b c := by
  by_cases h : a = b
  · subst b; simp [sep]
  · simp only [sep, if_neg h]
    split <;> omega

theorem symSep (a b : α) : sep a b = sep b a := by
  simp [sep, eq_comm]

def turns (a : Nat → α) : Nat :=
  sep (a 0) (a 1) + sep (a 1) (a 2) + sep (a 2) (a 3) + sep (a 3) (a 4)

theorem atPort (a : Nat → α) (j : Nat) (hj : j ≤ 4) : sep (a 0) (a j) ≤ turns a := by
  have h₂ := tri (a 0) (a 1) (a 2)
  have h₃ := tri (a 0) (a 2) (a 3)
  have h₄ := tri (a 0) (a 3) (a 4)
  have h₀ : sep (a 0) (a 0) = 0 := by simp [sep]
  unfold turns
  have : j = 0 ∨ j = 1 ∨ j = 2 ∨ j = 3 ∨ j = 4 := by omega
  rcases this with rfl|rfl|rfl|rfl|rfl <;> omega

def total (vs : List ι) (f : ι → Nat) : Nat := (vs.map f).sum

theorem permTotal (f : ι → Nat) {xs ys : List ι} (h : xs.Perm ys) :
    total xs f = total ys f := by
  induction h with
  | nil => rfl
  | cons x _ ih => change f x + _ = f x + _; exact congrArg (f x + ·) ih
  | swap x y l => simp [total, Nat.add_left_comm]
  | trans _ _ ih jh => exact ih.trans jh

theorem portBound (vs : List ι) (A B : ι → Nat → α) (j : Nat) (hj : j ≤ 4)
    (t : ι → ι) (hp : (vs.map t).Perm vs) :
    total vs (fun v => sep (A v 0) (A (t v) 0)) ≤
      total vs (fun v => turns (A v)) + total vs (fun v => turns (B v)) +
      total vs (fun v => sep (A v 0) (B v 0)) +
      total vs (fun v => sep (A v j) (B (t v) j)) := by
  rw [← permTotal (fun v => turns (B v)) hp,
      ← permTotal (fun v => sep (A v 0) (B v 0)) hp]
  clear hp
  induction vs with
  | nil => simp [total]
  | cons x xs ih =>
    have h := tri (A x 0) (A x j) (A (t x) 0)
    have i := tri (A x j) (B (t x) j) (A (t x) 0)
    have l := tri (A (t x) 0) (B (t x) 0) (B (t x) j)
    rw [symSep (B (t x) j) (A (t x) 0)] at i
    have x₁ := atPort (A x) j hj
    have x₂ := atPort (B (t x)) j hj
    simp only [total, List.map_cons, List.sum_cons] at ih ⊢
    omega

def four (f : Nat → Nat) := f 1 + f 2 + f 3 + f 4

-- A and B label physical positions. T sends a source to its destination.
def edges (vs : List ι) (T : Nat → ι → ι) (A : ι → Nat → α) :=
  four fun j => total vs fun v => sep (A v 0) (A (T j v) 0)

def splits (vs : List ι) (T : Nat → ι → ι) (A B : ι → Nat → α) :=
  total vs (fun v => sep (A v 0) (B v 0)) +
    four fun j => total vs fun v => sep (A v j) (B (T j v) j)

def switches (vs : List ι) (A B : ι → Nat → α) :=
  total vs (fun v => turns (A v)) + total vs (fun v => turns (B v))

theorem order (vs : List ι) (T : Nat → ι → ι) (A B : ι → Nat → α)
    (ht : ∀ j, 1 ≤ j → j ≤ 4 → (vs.map (T j)).Perm vs) :
    edges vs T A ≤ 4 * (switches vs A B + splits vs T A B) := by
  have step (j : Nat) (p : 1 ≤ j) (q : j ≤ 4) :=
    portBound vs A B j q (T j) (ht j p q)
  have h₁ := step 1 (by decide) (by decide)
  have h₂ := step 2 (by decide) (by decide)
  have h₃ := step 3 (by decide) (by decide)
  have h₄ := step 4 (by decide) (by decide)
  simp only [edges, switches, splits, four]
  omega

#print axioms order
end OrderReview
