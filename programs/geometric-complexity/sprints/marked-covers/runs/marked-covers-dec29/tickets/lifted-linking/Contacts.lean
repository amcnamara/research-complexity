import Std

/- Integer algebra of lifted balls. A contact type C keeps parallel balls distinct.
   The sheet list S has no repeats and enumerates every sheet exactly once. -/
namespace Contacts

variable {D C : Type}

def total {α : Type} (xs : List α) (f : α → Int) : Int :=
  (xs.map f).sum

theorem total_cons {α : Type} (a : α) (xs : List α) (f : α → Int) :
    total (a :: xs) f = f a + total xs f := by
  simp [total]

theorem total_zero {α : Type} (xs : List α) :
    total xs (fun _ => 0) = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [total_cons, ih]

theorem total_add {α : Type} (xs : List α) (f g : α → Int) :
    total xs (fun i => f i + g i) = total xs f + total xs g := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp only [total_cons, ih]; omega

theorem total_sub {α : Type} (xs : List α) (f g : α → Int) :
    total xs (fun i => f i - g i) = total xs f - total xs g := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp only [total_cons, ih]; omega

theorem total_mul {α : Type} (xs : List α) (a : Int) (f : α → Int) :
    total xs (fun i => a * f i) = a * total xs f := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp only [total_cons, ih, Int.mul_add]

theorem swap (s : List D) (cs : List C) (f : D → C → Int) :
    total s (fun i => total cs (f i)) = total cs (fun c => total s (fun i => f i c)) := by
  induction s with
  | nil => simp only [show ∀ g : D → Int, total [] g = 0 from fun _ => rfl, total_zero]
  | cons i s ih => simp only [total_cons, ih, total_add]

variable [DecidableEq D]

def δ (i j : D) : Int := if i = j then 1 else 0

theorem sample (s : List D) (nd : s.Nodup) (x : D → Int) (j : D) :
    total s (fun i => x i * δ i j) = if j ∈ s then x j else 0 := by
  induction s with
  | nil => simp [total]
  | cons i s ih =>
    obtain ⟨fresh, tail⟩ := List.nodup_cons.mp nd
    rw [total_cons, ih tail]
    by_cases h : i = j
    · subst i
      simp [δ, fresh]
    · simp [δ, h, Ne.symm h]

theorem isolate (s : List D) (nd : s.Nodup) (all : ∀ j, j ∈ s)
    (f g : D → Int) (i : D) (same : total s f = total s g)
    (other : ∀ j, i ≠ j → f j = g j) : f i = g i := by
  have keep : (fun j => (f j - g j) * δ j i) = (fun j => f j - g j) := by
    funext j
    by_cases h : j = i
    · simp [h, δ]
    · simp [δ, h, other j (Ne.symm h)]
  have h := sample s nd (fun j => f j - g j) i
  rw [keep, total_sub, same, if_pos (all i)] at h
  omega

variable (l r : C → D) (cs : List C) (w : C → Int)

-- Each lifted ball connects sheets l c, r c and has signed closure linking w c.
def entry (i j : D) : Int :=
  total cs fun c => w c * (δ i (l c) - δ i (r c)) * (δ j (r c) - δ j (l c))

def mixed (i j : D) : Int :=
  total cs fun c => w c * (δ i (l c) * δ j (r c) + δ i (r c) * δ j (l c))

theorem off_diagonal {i j : D} (h : i ≠ j) :
    entry l r cs w i j = mixed l r cs w i j := by
  unfold entry mixed
  congr 1
  funext c
  by_cases a : i = l c <;> by_cases b : i = r c <;>
    by_cases d : j = l c <;> by_cases e : j = r c <;>
    simp_all [δ] <;> omega

theorem projected (s : List D) (nd : s.Nodup) (all : ∀ j, j ∈ s) (i : D) :
    total s (entry l r cs w i) = 0 := by
  have one (k : D) : total s (fun j => δ j k) = 1 := by
    simpa [all k] using sample s nd (fun _ => 1) k
  unfold entry
  rw [swap]
  simp only [total_mul, total_sub, one, Int.sub_self, Int.mul_zero, total_zero]

theorem reconstruct (s : List D) (nd : s.Nodup) (all : ∀ j, j ∈ s)
    (A : D → D → Int) (rows : ∀ i, total s (A i) = 0)
    (hits : ∀ i j, i ≠ j → A i j = mixed l r cs w i j) :
    A = entry l r cs w := by
  have h (i j : D) (ne : i ≠ j) : A i j = entry l r cs w i j :=
    (hits i j ne).trans (off_diagonal l r cs w ne).symm
  funext i j
  by_cases hij : i = j
  · subst j
    exact isolate s nd all (A i) (entry l r cs w i) i
      ((rows i).trans (projected l r cs w s nd all i).symm) (h i)
  · exact h i j hij

theorem normalized (i j : D) : entry l r cs (fun _ => 0) i j = 0 := by
  simp [entry, total_zero]

def form (s : List D) (A : D → D → Int) (x : D → Int) : Int :=
  total s fun i => x i * total s (fun j => x j * A i j)

theorem evaluate (s : List D) (nd : s.Nodup) (all : ∀ j, j ∈ s)
    (x : D → Int) (a : Int) (u v : D) :
    total s (fun j => x j * (a * (δ j u - δ j v))) = a * (x u - x v) := by
  have commute (j : D) : x j * (a * (δ j u - δ j v)) =
      a * (x j * δ j u - x j * δ j v) := by
    rw [← Int.mul_sub, ← Int.mul_assoc, Int.mul_comm (x j), Int.mul_assoc]
  simp only [commute, total_mul, total_sub, sample s nd x, if_pos (all _)]

omit [DecidableEq D] in
theorem weighted_swap (s : List D) (x : D → Int) (f : D → C → Int) :
    total s (fun i => x i * total cs (f i)) =
      total cs (fun c => total s (fun i => x i * f i c)) := by
  rw [← swap s cs (fun i c => x i * f i c)]
  simp only [total_mul]

theorem energy (s : List D) (nd : s.Nodup) (all : ∀ j, j ∈ s) (x : D → Int) :
    form s (entry l r cs (fun _ => -1)) x =
      total cs (fun c => (x (l c) - x (r c)) * (x (l c) - x (r c))) := by
  unfold form entry
  have row (i : D) :
      total s (fun j => x j * total cs (fun c => -1 * (δ i (l c) - δ i (r c)) *
        (δ j (r c) - δ j (l c)))) =
      total cs (fun c => (x (l c) - x (r c)) * (δ i (l c) - δ i (r c))) := by
    rw [weighted_swap]
    congr 1
    funext c
    rw [evaluate s nd all, Int.neg_mul, Int.one_mul, Int.neg_mul,
        Int.mul_comm, ← Int.neg_mul, Int.neg_sub]
  simp only [row]
  rw [weighted_swap]
  simp only [evaluate s nd all]

def squares (x : D → Int) : Int :=
  total cs fun c => (x (l c) - x (r c)) * (x (l c) - x (r c))

omit [DecidableEq D] in
theorem nonnegative (x : D → Int) : 0 ≤ squares l r cs x := by
  unfold squares
  induction cs with
  | nil => exact Int.le_refl _
  | cons c cs ih =>
    rw [total_cons]
    apply Int.add_nonneg _ ih
    rcases Int.le_total 0 (x (l c) - x (r c)) with h | h
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h

omit [DecidableEq D] in
theorem vanish (x : D → Int) (h : squares l r cs x = 0) :
    ∀ c ∈ cs, x (l c) = x (r c) := by
  induction cs with
  | nil => simp
  | cons c cs ih =>
    have tail := nonnegative l r cs x
    have head := nonnegative l r [c] x
    simp only [squares, total_cons, show ∀ f : C → Int, total [] f = 0 from fun _ => rfl]
      at h head tail
    have prod : (x (l c) - x (r c)) * (x (l c) - x (r c)) = 0 := by omega
    rw [List.forall_mem_cons]
    exact ⟨Int.sub_eq_zero.mp ((Int.mul_eq_zero.mp prod).elim id id), ih (by
      unfold squares
      omega)⟩

inductive Walk : D → D → Prop where
  | stay (i : D) : Walk i i
  | forward {i : D} {c : C} : Walk i (l c) → c ∈ cs → Walk i (r c)
  | backward {i : D} {c : C} : Walk i (r c) → c ∈ cs → Walk i (l c)

theorem constant_of_zero (s : List D) (nd : s.Nodup) (all : ∀ j, j ∈ s)
    (connected : ∀ i j, Walk l r cs i j) (x : D → Int)
    (zero : form s (entry l r cs (fun _ => -1)) x = 0) (i j : D) : x i = x j := by
  rw [energy l r cs s nd all] at zero
  have edge := vanish l r cs x zero
  induction connected i j with
  | stay => rfl
  | forward _ mem ih => exact ih.trans (edge _ mem)
  | backward _ mem ih => exact ih.trans (edge _ mem).symm

theorem double_det (q r : Int) :
    (1 + 2 * r * q) * (1 + 2 * r * q) -
      (-(2 * r * q)) * (-(2 * r * q)) = 1 + 4 * r * q := by
  rw [Int.neg_mul_neg, Int.add_mul, Int.mul_add (2 * r * q), Int.one_mul, Int.mul_one]
  have h : 4 * r * q = 2 * r * q + 2 * r * q := by
    rw [← Int.add_mul, ← Int.add_mul]
    rfl
  omega

#print axioms reconstruct
#print axioms normalized
#print axioms energy
#print axioms constant_of_zero
#print axioms double_det

end Contacts
