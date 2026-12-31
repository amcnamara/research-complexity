import Entropy

/-!
Use the reviewed four-entry estimate and two of the three projections from
udisj-dec31/ud-check, Entropy.lean. Keep the actual single-hit gaps.
-/

namespace Transport
open DisjointCheck
noncomputable section

variable {m : ℕ} {ι : Type} [Fintype ι]

private lemma headHits (A B : Mask m) (a b : Bool) :
    hits (k := m+1) (Fin.cons a A) (Fin.cons b B) =
      (if a && b then 1 else 0) + hits A B := by
  simp only [hits, Fin.sum_univ_succ, Fin.cons_zero, Fin.cons_succ]

abbrev Score (m : ℕ) := Mask m → Mask m → ℝ
def restrictBit (s : Score (m+1)) (a b : Bool) : Score m :=
  fun A B => s (Fin.cons a A) (Fin.cons b B)

/-- A uniform row, a column of marginal density 1/6, and disjointness. -/
def mix (s : Score (m+1)) : Score m :=
  fun A B => restrictBit s false false A B / 3 +
    restrictBit s true false A B / 2 + restrictBit s false true A B / 6

def mean : (m : ℕ) → Score m → ℝ
  | 0, s => s (fun _ => false) (fun _ => false)
  | m+1, s => mean m (mix s)

/-- Sum over one marked hit, all other coordinates averaged by mix. -/
def charge : (m : ℕ) → Score m → ℝ
  | 0, _ => 0
  | m+1, s => mean m (restrictBit s true true) + charge m (mix s)

private lemma mean_le (f g : Score m) (h : ∀ A B, hits A B = 0 → f A B ≤ g A B) :
    mean m f ≤ mean m g := by
  induction m with
  | zero => exact h _ _ (by simp [hits])
  | succ n ih =>
    rw [mean, mean]
    apply ih
    intro A B d
    unfold mix restrictBit
    exact add_le_add (add_le_add
      (div_le_div_of_nonneg_right (h _ _ (by simp [headHits, d])) (by norm_num))
      (div_le_div_of_nonneg_right (h _ _ (by simp [headHits, d])) (by norm_num)))
      (div_le_div_of_nonneg_right (h _ _ (by simp [headHits, d])) (by norm_num))

private lemma mean_lin (u v : ℝ) (f g : Score m) :
    mean m (fun A B => u * f A B + v * g A B) = u * mean m f + v * mean m g := by
  induction m with
  | zero => rfl
  | succ n ih =>
    rw [mean, mean, mean, ← ih]
    congr 1
    funext A B
    simp only [mix, restrictBit]
    ring

private lemma charge_lin (u v : ℝ) (f g : Score m) :
    charge m (fun A B => u * f A B + v * g A B) =
      u * charge m f + v * charge m g := by
  induction m with
  | zero => simp [charge]
  | succ n ih =>
    have em : mix (m := n) (fun A B => u * f A B + v * g A B) =
        fun A B => u * mix f A B + v * mix g A B := by
      funext A B
      simp only [mix, restrictBit]
      ring
    rw [charge, charge, charge, em, ih]
    have h := mean_lin u v (restrictBit f true true) (restrictBit g true true)
    change mean n (restrictBit (fun A B => u * f A B + v * g A B) true true) =
      u * mean n (restrictBit f true true) + v * mean n (restrictBit g true true) at h
    rw [h]
    ring

def fixed (T : Table ι (m+1) 0) : Table ι m 0 where
  P A B := T.P (Fin.cons true A) (Fin.cons false B)
  nn _ _ i := T.nn _ _ i
  rect _ _ _ _ i := T.rect _ _ _ _ i
  disj _ _ d := T.disj _ _ (by simp [headHits, d])
  once _ _ d := T.once _ _ (by simp [headHits, d])

def info (T : Table ι m 0) : Score m := fun A B => entropy (T.P A B)
def gap (T : Table ι m 0) : Score m := fun A B => 1 - ∑ i, T.P A B i

private lemma step_gain (T : Table ι (m+1) 0) :
    mean (m+1) (info T) + mean m (restrictBit (gap T) true true) / 12 ≤
      (mean m (info T.left) + mean m (info T.right) + mean m (info (fixed T))) / 3 := by
  have h : mean m (fun A B => 1 * mix (info T) A B +
      (1/12) * restrictBit (gap T) true true A B) ≤
      mean m (fun A B => (1/3) * (1 * info T.left A B + 1 * info T.right A B) +
        (1/3) * info (fixed T) A B) := by
    apply mean_le
    intro A B d
    have v := gain (δ := restrictBit (gap T) true true A B)
      (T.nn (Fin.cons false A) (Fin.cons false B)) (T.nn (Fin.cons true A) (Fin.cons false B))
      (T.nn (Fin.cons false A) (Fin.cons true B)) (T.nn (Fin.cons true A) (Fin.cons true B))
      (T.rect _ _ _ _) (T.disj _ _ (by simp [headHits, d])) (T.disj _ _ (by simp [headHits, d]))
      (T.disj _ _ (by simp [headHits, d])) (by simp [restrictBit, gap])
    simp only [mix, restrictBit, info, Table.left, Table.right, fixed] at v ⊢
    linarith only [v]
  rw [mean_lin, mean_lin, mean_lin] at h
  rw [mean]
  linarith only [h]

private lemma gap_split (T : Table ι (m+1) 0) :
    charge m (mix (gap T)) =
      (charge m (gap T.left) + charge m (gap T.right) + charge m (gap (fixed T))) / 3 := by
  have h : mix (gap T) = fun A B =>
      (1/3) * (1 * gap T.left A B + 1 * gap T.right A B) + (1/3) * gap (fixed T) A B := by
    funext A B
    simp only [mix, gap, restrictBit, Table.left, Table.right, fixed, blend,
      div_eq_mul_inv, ← Finset.sum_mul, Finset.sum_add_distrib]
    ring
  rw [h, charge_lin, charge_lin]
  ring

theorem entropy_budget [Nonempty ι] (T : Table ι m 0) :
    mean m (info T) + charge m (gap T) / 12 ≤ Real.log (Fintype.card ι) := by
  induction m with
  | zero =>
    simp only [mean, charge, zero_div, add_zero, info]
    exact ent_cap (T.nn _ _) (T.disj _ _ (by simp [hits]))
  | succ n ih =>
    rw [charge, gap_split]
    linarith only [ih T.left, ih T.right, ih (fixed T), step_gain T]

theorem rank_budget [Nonempty ι] (T : Table ι m 0) :
    charge m (gap T) / 12 ≤ Real.log (Fintype.card ι) := by
  have z : mean m (fun _ _ => 0) = 0 := by
    simpa only [zero_mul, add_zero] using mean_lin 0 0 (info T) (info T)
  have h := mean_le (fun _ _ => 0) (info T) fun A B d =>
    ent_nonneg (T.nn A B) (T.disj A B d)
  linarith only [h, z, entropy_budget T]

#print axioms rank_budget

section Allocation
variable {A B L I : Type} [Fintype A] [Fintype B] [Fintype L] [Fintype I]

def generated (u : I → A → ℝ) (g : A → ℝ) : Prop :=
  ∃ c : I → ℝ, (∀ i, 0 ≤ c i) ∧ (∀ a, g a = ∑ i, c i * u i a)

private lemma extend (f g : A → ℝ) (u : I → A → ℝ)
    (pos : ∀ i, 0 ≤ ∑ a, f a * u i a) (cone : generated u g) :
    0 ≤ ∑ a, f a * g a := by
  obtain ⟨c, hc, he⟩ := cone
  have v := Finset.sum_nonneg (s := Finset.univ) (fun i _ => mul_nonneg (hc i) (pos i))
  simp only [he, Finset.mul_sum]
  rw [Finset.sum_comm]
  simp only [Finset.mul_sum] at v
  simpa only [mul_left_comm] using v

/-- Three readings protect the conditional evaluation of any one
recorded slack after a partition using two readings. -/
theorem conditional (u : I → A → ℝ) (f g s : A → ℝ)
    (pos : ∀ i j k, 0 ≤ ∑ a, f a * (u i a * (u j a * u k a)))
    (cg : generated (fun ij : I × I => fun a => u ij.1 a * u ij.2 a) g)
    (cs : generated u s) :
    0 ≤ ∑ a, (f a * g a) * s a := by
  apply extend _ _ _ _ cs
  intro i
  have v : 0 ≤ ∑ a, (f a * u i a) * g a := by
    apply extend _ _ _ _ cg
    rintro ⟨j,k⟩
    simpa only [mul_assoc] using pos i j k
  simpa only [mul_assoc, mul_comm, mul_left_comm] using v

/-- The refinements can be different for every column. -/
theorem conserve (f : B → A → ℝ) (g : B → L → A → ℝ) (s : B → A → ℝ)
    (part : ∀ b a, ∑ l, g b l a = 1) :
    (∑ b, ∑ l, ∑ a, (f b a * g b l a) * s b a) = ∑ b, ∑ a, f b a * s b a := by
  apply Finset.sum_congr rfl
  intro b _
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro a _
  rw [← Finset.sum_mul, ← Finset.mul_sum, part, mul_one]

theorem physical (f : B → A → ℝ) (g : B → L → A → ℝ) (π s : A → ℝ)
    (part : ∀ b a, ∑ l, g b l a = 1) (mass : ∀ a, ∑ b, f b a = π a) :
    (∑ b, ∑ l, ∑ a, (f b a * g b l a) * s a) = ∑ a, π a * s a := by
  rw [conserve f g (fun _ => s) part, Finset.sum_comm]
  simp only [← Finset.sum_mul, mass]

/-- h is the input support of Q, w the input price at each designated
target point. q is the optimal Q value at the corresponding refined price. -/
theorem loss (f : B → A → ℝ) (g : B → L → A → ℝ) (π h : A → ℝ)
    (w : B → A → ℝ) (q : B → L → ℝ)
    (part : ∀ b a, ∑ l, g b l a = 1) (mass : ∀ a, ∑ b, f b a = π a)
    (bound : ∀ b l, q b l ≤ ∑ a, f b a * g b l a * (h a - w b a)) :
    ∑ b, ∑ l, q b l ≤ (∑ a, π a * h a) - ∑ b, ∑ a, f b a * w b a := by
  have v := Finset.sum_le_sum (s := Finset.univ) (fun b _ =>
    Finset.sum_le_sum (s := Finset.univ) (fun l _ => bound b l))
  simp only [mul_sub, Finset.sum_sub_distrib] at v
  rw [physical f g π h part mass, conserve f g w part] at v
  exact v

/-- In a lift based at a feasible point, dotting dual multipliers
with the slacks gives centered value. The affine center cancels. -/
theorem reverse_cost (s : I → ℝ) (src : B → L → I → ℝ) (dst : A → I → ℝ)
    (cost : B → L → ℝ) (demand : A → ℝ)
    (optimal : ∀ b l, ∑ i, src b l i * s i = cost b l)
    (feasible : ∀ a, demand a ≤ ∑ i, dst a i * s i)
    (totals : ∀ i, ∑ a, dst a i = ∑ b, ∑ l, src b l i) :
    ∑ a, demand a ≤ ∑ b, ∑ l, cost b l := by
  calc
    _ ≤ ∑ a, ∑ i, dst a i * s i := Finset.sum_le_sum (fun a _ => feasible a)
    _ = ∑ i, ∑ b, ∑ l, src b l i * s i := by
      rw [Finset.sum_comm]
      simp only [← Finset.sum_mul, totals]
    _ = _ := by
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro b _
      rw [Finset.sum_comm]
      simp only [optimal]

#print axioms conditional
#print axioms physical
#print axioms loss
#print axioms reverse_cost
end Allocation

end
end Transport
