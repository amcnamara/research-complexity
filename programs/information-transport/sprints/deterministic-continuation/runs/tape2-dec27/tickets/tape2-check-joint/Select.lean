import Std

/-!
A joint choice under three counting constraints. A candidate is a group of
visits. Its charges count mutable letters, exposed sites (including adjacent
tiles), and exposed moves (including either endpoint). The charges may
overcount. No independence among them is assumed.
-/
namespace JointCheck

variable {ι : Type}

def total (cost : ι → Nat) : List ι → Nat
  | [] => 0
  | x :: xs => cost x + total cost xs

private theorem append (f : ι → Nat) (xs ys : List ι) :
    total f (xs ++ ys) = total f xs + total f ys := by
  induction xs with
  | nil => simp [total]
  | cons _ _ ih => simp only [List.cons_append, total, ih, Nat.add_assoc]

private theorem reorder (f : ι → Nat) {xs ys : List ι} (p : xs.Perm ys) :
    total f xs = total f ys := by
  induction p with
  | nil => rfl
  | cons _ _ ih => simp only [total, ih]
  | swap => simp only [total]; ac_rfl
  | trans _ _ l r => exact l.trans r

private theorem boundedBelow (f : ι → Nat) (b : Nat) (ys : List ι)
    (lo : ∀ y ∈ ys, b ≤ f y) : ys.length * b ≤ total f ys := by
  induction ys with
  | nil => simp [total]
  | cons y ys ih =>
    rw [List.length_cons, Nat.succ_mul, Nat.add_comm, total]
    exact Nat.add_le_add (lo y (by simp)) (ih (by intro z hz; exact lo z (by simp [hz])))

private theorem compareParts (f : ι → Nat) (xs ys : List ι)
    (sorted : ∀ x ∈ xs, ∀ y ∈ ys, f x ≤ f y) :
    ys.length * total f xs ≤ xs.length * total f ys := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    rw [total, Nat.mul_add, List.length_cons, Nat.succ_mul, Nat.add_comm (xs.length * _)]
    exact Nat.add_le_add (boundedBelow f _ ys (sorted x (by simp)))
      (ih (by intro z hz; exact sorted z (by simp [hz])))

/-- The cheapest m distinct candidates cost at most their proportion of the total. -/
theorem cheapest (pool : List ι) (nd : pool.Nodup) (m : Nat) (enough : m ≤ pool.length)
    (f : ι → Nat) :
    ∃ xs, xs ⊆ pool ∧ xs.Nodup ∧ xs.length = m ∧
      pool.length * total f xs ≤ m * total f pool := by
  let cmp := fun (i j : ι) => decide (f i ≤ f j)
  let sorted := pool.mergeSort cmp
  let xs := sorted.take m
  let ys := sorted.drop m
  have perm : (xs ++ ys).Perm pool := by
    rw [show xs ++ ys = sorted from List.take_append_drop _ _]
    exact List.mergeSort_perm pool cmp
  have len : xs.length = m := by
    have p : sorted.Perm pool := List.mergeSort_perm pool cmp
    exact List.length_take.trans (Nat.min_eq_left (p.length_eq.symm ▸ enough))
  have ordered : (xs ++ ys).Pairwise (fun i j => cmp i j = true) := by
    rw [show xs ++ ys = sorted from List.take_append_drop _ _]
    apply List.sorted_mergeSort
    · simpa [cmp] using (fun (a b c : ι) (h : f a ≤ f b) (k : f b ≤ f c) => Nat.le_trans h k)
    · intro a b
      simp [cmp, Nat.le_total (f a) (f b)]
  have h := compareParts f xs ys (by
    intro i hi j hj
    exact of_decide_eq_true ((List.pairwise_append.mp ordered).2.2 i hi j hj))
  have part : xs.Sublist (xs ++ ys) := List.sublist_append_left _ _
  refine ⟨xs, fun _ hi => perm.subset (part.subset hi), part.nodup (perm.symm.nodup nd), len, ?_⟩
  rw [← perm.length_eq, List.length_append, ← reorder f perm, append,
      Nat.add_mul, Nat.mul_add, len]
  rw [len] at h
  exact Nat.add_le_add_left h _

variable (e s t : ι → Nat) (B r T : Nat)

private def weight (x : ι) := e x * (r*T) + s x * (B*T) + t x * (B*r)

private theorem expand (xs : List ι) :
    total (weight e s t B r T) xs =
      total e xs * (r*T) + total s xs * (B*T) + total t xs * (B*r) := by
  induction xs with
  | nil => simp [total]
  | cons _ _ ih =>
    simp only [total, ih, weight, Nat.add_mul]
    ac_rfl

private theorem unitBound {q f a w C Z : Nat} (pos : 0 < f)
    (eq : q * f = C) (small : a * f ≤ w) (price : B * w ≤ 1152 * Z * C) :
    B * a ≤ 1152 * Z * q := by
  apply Nat.le_of_mul_le_mul_right _ pos
  rw [Nat.mul_assoc, Nat.mul_assoc (1152*Z), eq]
  exact Nat.le_trans (Nat.mul_le_mul_left _ small) price

private theorem preserve {Z a q : Nat} (b : 0 < B)
    (room : 16384 * Z ≤ B) (small : B * a ≤ 1152 * Z * q) :
    8 * a ≤ q := by
  apply Nat.le_of_mul_le_mul_left _ b
  rw [Nat.mul_left_comm]
  exact Nat.le_trans (Nat.mul_le_mul_left 8 small)
    (by rw [← Nat.mul_assoc]; exact Nat.mul_le_mul_right q (by omega))

/-- One set of m groups, chosen before the replacement patterns. The
second and third budgets protect the same lists for all mixtures. -/
theorem jointChoice (pool : List ι) (nd : pool.Nodup) {Z m : Nat}
    (enough : m ≤ pool.length) (pos : 0 < pool.length)
    (b : 0 < B) (sr : 0 < r) (st : 0 < T)
    (room : 16384 * Z ≤ B) (ratio : B * m ≤ 192 * Z * pool.length)
    (letters : total e pool ≤ B) (sites : total s pool ≤ 3 * r)
    (moves : total t pool ≤ 2 * T) :
    ∃ xs, xs ⊆ pool ∧ xs.Nodup ∧ xs.length = m ∧
      total e xs ≤ 1152 * Z ∧ 8 * total s xs ≤ r ∧ 8 * total t xs ≤ T := by
  let C := B * r * T
  let f := weight e s t B r T
  have bound : total f pool ≤ 6 * C := by
    rw [show f = weight e s t B r T from rfl, expand]
    calc
      _ ≤ B * (r*T) + (3*r) * (B*T) + (2*T) * (B*r) :=
        Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul_right _ letters)
          (Nat.mul_le_mul_right _ sites)) (Nat.mul_le_mul_right _ moves)
      _ = C + 3*C + 2*C := by
        unfold C
        congr 1
        · congr 1 <;> ac_rfl
        · ac_rfl
      _ = _ := by omega
  obtain ⟨xs,sub,uniq,len,pay⟩ := cheapest pool nd m enough f
  have price : B * total f xs ≤ 1152 * Z * C := by
    apply Nat.le_of_mul_le_mul_left _ pos
    calc
      _ = B * (pool.length * total f xs) := by ac_rfl
      _ ≤ B * (m * (6*C)) := Nat.mul_le_mul_left _ (Nat.le_trans pay (Nat.mul_le_mul_left _ bound))
      _ = B * m * (6*C) := by ac_rfl
      _ ≤ (192 * Z * pool.length) * (6*C) := Nat.mul_le_mul_right _ ratio
      _ = pool.length * ((192*6) * Z * C) := by ac_rfl
      _ = _ := rfl
  have eq := expand e s t B r T xs
  change total f xs = _ at eq
  refine ⟨xs, sub, uniq, len, ?_, ?_, ?_⟩
  · apply Nat.le_of_mul_le_mul_left _ b
    rw [Nat.mul_comm B (1152 * Z)]
    exact unitBound B (Nat.mul_pos sr st) (by unfold C; ac_rfl)
      (by rw [eq]; omega) price
  · exact preserve B b room (unitBound B (Nat.mul_pos b st)
      (by unfold C; ac_rfl) (by rw [eq]; omega) price)
  · exact preserve B b room (unitBound B (Nat.mul_pos b sr)
      (by unfold C; ac_rfl) (by rw [eq]; omega) price)

#print axioms cheapest
#print axioms jointChoice

end JointCheck
