import Std

/-!
Weighted path counting for arbitrary adaptive lists of child coordinates.
Each terminal label can ignore a small set of positions. A path may use
other positions, and only a fraction of its coordinates need be ignored.
-/
namespace Host.Cover

variable {ι σ : Type}

/-- The score of a single label on the recorded reverse path. -/
def score (hit : ι → σ → Bool) (r b : Nat) (i : ι) : List σ → Nat
  | [] => 1
  | x::p => (if hit i x then r else b) * score hit r b i p

def total (hit : ι → σ → Bool) (r b : Nat) (is : List ι) (p : List σ) :=
  (is.map (fun i => score hit r b i p)).sum

variable {r b : Nat} {hit : ι → σ → Bool}

theorem mass (i : ι) (p xs : List σ) :
    (xs.map (fun x => score hit r b i (x::p))).sum =
      ((xs.filter (hit i)).length * r + (xs.filter (fun x => !hit i x)).length * b)
        * score hit r b i p := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    rw [List.map_cons, List.sum_cons, ih]
    cases e : hit i x <;>
      simp [List.filter_cons, score, e, Nat.add_mul, Nat.mul_add] <;> omega

theorem add_over {α : Type} (xs : List α) (u v : α → Nat) :
    (xs.map (fun x => u x + v x)).sum = (xs.map u).sum + (xs.map v).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp only [List.map_cons, List.sum_cons, ih]; omega

theorem constantSum (xs : List σ) (v : Nat) :
    (xs.map (fun _ => v)).sum = xs.length * v := by
  induction xs with
  | nil => simp
  | cons _ _ ih => simp [ih, Nat.add_mul, Nat.add_comm]

theorem oneTerm (xs : List Nat) (t : Nat) (h : t ∈ xs) : t ≤ xs.sum := by
  induction xs with
  | nil => simp at h
  | cons x ys ih =>
    rw [List.sum_cons]
    rcases List.mem_cons.mp h with e | e
    · omega
    · have := ih e
      omega

theorem potential (is : List ι) (p xs : List σ) (len : xs.length = r)
    (cap : ∀ i ∈ is, (xs.filter (hit i)).length ≤ b) :
    (xs.map (fun x => total hit r b is (x::p))).sum ≤
      r * (2*b) * total hit r b is p := by
  induction is with
  | nil => simp [total, constantSum]
  | cons i is ih =>
    have e := cap i (by simp)
    have f : (xs.filter (fun x => !hit i x)).length ≤ r :=
      Nat.le_trans (List.length_filter_le _ _) (Nat.le_of_eq len)
    have small : ((xs.filter (hit i)).length * r +
         (xs.filter (fun x => !hit i x)).length * b) ≤ r * (2*b) := by
      apply Nat.le_trans (Nat.add_le_add (Nat.mul_le_mul_right r e) (Nat.mul_le_mul_right b f))
      rw [Nat.mul_comm b r, ← Nat.mul_add, Nat.two_mul]
      exact Nat.le_refl _
    have eq (t : List σ) : total hit r b (i::is) t =
        score hit r b i t + total hit r b is t := by simp [total]
    simp only [eq]
    rw [add_over xs (fun x => score hit r b i (x::p)) (fun x => total hit r b is (x::p)),
        mass, Nat.mul_add (r * (2*b))]
    exact Nat.add_le_add (Nat.mul_le_mul_right _ small) (ih (fun j hj => cap j (by simp [hj])))

theorem choose_child {P : σ → Nat} {B : Nat} {xs : List σ} (pos : 0 < xs.length)
    (upper : (xs.map P).sum ≤ xs.length * B) : ∃ x ∈ xs, P x ≤ B := by
  by_cases H : ∃ x ∈ xs, P x ≤ B
  · exact H
  · have big : xs.length * (B+1) ≤ (xs.map P).sum := by
      clear pos upper
      induction xs with
      | nil => simp
      | cons y ys ih =>
        have a : B+1 ≤ P y := Nat.lt_of_not_le (fun h => H ⟨y, by simp, h⟩)
        have e := ih (fun ⟨x,h,g⟩ => H ⟨x, by simp [h], g⟩)
        rw [List.length_cons, Nat.add_mul, Nat.one_mul, List.map_cons, List.sum_cons, Nat.add_comm _ (B+1)]
        exact Nat.add_le_add a e
    rw [Nat.mul_add, Nat.mul_one] at big
    omega

/-- Each live node can pick its own sublist of exactly r child labels. -/
inductive Branches (is : List ι) (hit : ι → σ → Bool) (r b T : Nat) :
    Nat → List σ → Prop where
  | leaf {p} : (∃ i ∈ is, T ≤ score hit r b i p) → Branches is hit r b T 0 p
  | step {p d} (xs : List σ) : xs.length = r →
      (∀ i ∈ is, (xs.filter (hit i)).length ≤ b) →
      (∀ x ∈ xs, Branches is hit r b T d (x::p)) →
      Branches is hit r b T (d+1) p

theorem pathBound {is : List ι} {T d : Nat} {p : List σ} (pos : 0 < r)
    (tree : Branches is hit r b T d p) :
    T ≤ (2*b)^d * total hit r b is p := by
  induction tree with
  | @leaf p e =>
    obtain ⟨i,hi,h⟩ := e
    simp only [Nat.pow_zero, Nat.one_mul]
    apply Nat.le_trans h
    unfold total
    exact oneTerm _ _ (List.mem_map.mpr ⟨i,hi,rfl⟩)
  | @step p d xs len cap _ ih =>
    have w := potential is p xs len cap
    rw [Nat.mul_assoc] at w
    obtain ⟨x,hx,h⟩ := choose_child (xs := xs) (P := fun x => total hit r b is (x::p))
      (B := 2*b * total hit r b is p) (by omega) (by rw [len]; exact w)
    rw [Nat.pow_succ, Nat.mul_assoc]
    exact Nat.le_trans (ih x hx) (Nat.mul_le_mul_left _ h)

theorem capacity {is : List ι} {T d : Nat} (pos : 0 < r)
    (tree : Branches is hit r b T d []) : T ≤ (2*b)^d * is.length := by
  have e : total hit r b is [] = is.length := by
    simp [total, score, constantSum]
  simpa [e] using pathBound pos tree

theorem hitPower (i : ι) (p : List σ) :
    score hit r b i p =
      r^((p.filter (hit i)).length) * b^(p.length - (p.filter (hit i)).length) := by
  induction p with
  | nil => simp [score]
  | cons x p ih =>
    have h := List.length_filter_le (hit i) p
    rw [score, ih, List.length_cons, List.filter_cons]
    cases e : hit i x with
    | true =>
      simp only [if_true, List.length_cons, Nat.add_sub_add_right, Nat.pow_succ]
      ac_rfl
    | false =>
      simp only [Bool.false_eq_true, ↓reduceIte]
      rw [show p.length + 1 - (p.filter (hit i)).length =
          (p.length - (p.filter (hit i)).length) + 1 by omega, Nat.pow_succ]
      ac_rfl

theorem leafCost {z : Nat} {i : ι} {p : List σ}
    (br : b ≤ r) (e : z ≤ (p.filter (hit i)).length) :
    r^z * b^(p.length-z) ≤ score hit r b i p := by
  rw [hitPower]
  have hj := List.length_filter_le (hit i) p
  generalize (p.filter (hit i)).length = j at *
  · rw [show p.length-z = (j-z) + (p.length-j) by omega, Nat.pow_add, ← Nat.mul_assoc]
    apply Nat.mul_le_mul_right
    have e' := Nat.mul_le_mul_left (r^z) (Nat.pow_le_pow_left br (j-z))
    rw [← Nat.pow_add, Nat.add_sub_of_le e] at e'
    exact e'

#print axioms leafCost
#print axioms capacity
end Host.Cover
