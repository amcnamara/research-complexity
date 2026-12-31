
/- Append to the pinned ud-check/Entropy.lean as in verification.md.
   Replace exact disjoint mass by a two-sided bound. Accumulate just
   the entropy inequalities along one-sided averages. -/
namespace DisjointCheck
namespace LiftChanges

open Real
noncomputable section

variable {ι : Type} [Fintype ι] {k : ℕ}

theorem subcap (p : ι → ℝ) (nn : ∀ i, 0 ≤ p i) (hi : ∑ i, p i ≤ 1) :
    entropy p ≤ log ((Fintype.card ι : ℝ) + 1) := by
  let w := 1 - ∑ i, p i
  have hw : 0 ≤ w := sub_nonneg.mpr hi
  have le : w ≤ 1 := sub_le_self _ (Finset.sum_nonneg fun i _ => nn i)
  have h : 0 ≤ atom w := neg_nonneg.mpr (mul_nonpos_of_nonneg_of_nonpos hw (log_nonpos hw le))
  let q : Option ι → ℝ := fun i => i.elim w p
  have hn : ∀ i, 0 ≤ q i := by
    rintro (_ | i)
    · exact hw
    exact nn i
  have hm : ∑ i, q i = 1 := by
    rw [Fintype.sum_option]
    change w + ∑ i, p i = 1
    exact sub_add_cancel _ _
  have cap := ent_cap hn hm
  rw [Fintype.card_option, Nat.cast_add, Nat.cast_one, entropy, Fintype.sum_option] at cap
  change atom w + entropy p ≤ _ at cap
  exact (le_add_of_nonneg_left h).trans cap

theorem increment {a x y z : ι → ℝ} (ha : ∀ i, 0 ≤ a i) (hx : ∀ i, 0 ≤ x i)
    (hy : ∀ i, 0 ≤ y i) (hz : ∀ i, 0 ≤ z i) (rect : ∀ i, x i * y i = a i * z i)
    (a1 : ∑ i, a i ≤ 1) (x1 : 7/9 ≤ ∑ i, x i) (y1 : 7/9 ≤ ∑ i, y i)
    (z1 : ∑ i, z i ≤ 1/9) :
    ((entropy a + entropy x)/2 + (entropy a + entropy y)/2)/2 + 1/18 ≤
      (entropy (blend a x) + entropy (blend a y))/2 := by
  have h := Finset.sum_le_sum (s := Finset.univ) fun i _ =>
    corner (ha i) (hx i) (hy i) (hz i) (rect i)
  simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, blend_gain] at h
  linarith only [h, a1, x1, y1, z1]

def score (f g : Mask k → ι → ℝ) :=
  roll k fun A B => entropy (fun i => f A i * g B i)

def fix (u : Bool) (f : Mask (k+1) → ι → ℝ) (A : Mask k) :=
  f (Fin.cons u A)

def avg (f : Mask (k+1) → ι → ℝ) (A : Mask k) :=
  blend (fix false f A) (fix true f A)

def ok (n : ℕ) (z : ℝ) :=
  (n = 0 → 7/9 ≤ z ∧ z ≤ 1) ∧ (n = 1 → z ≤ 1/9)

lemma okhalf {n : ℕ} {a b : ℝ} (ha : ok n a) (hb : ok n b) : ok n ((a+b)/2) := by
  constructor
  · intro hn
    constructor <;> linarith [(ha.1 hn).1, (ha.1 hn).2, (hb.1 hn).1, (hb.1 hn).2]
  intro hn
  linarith [ha.2 hn, hb.2 hn]

theorem potential (f g : Mask k → ι → ℝ)
    (hf : ∀ A i, 0 ≤ f A i) (hg : ∀ B i, 0 ≤ g B i)
    (mass : ∀ A B, ok (hits A B) (∑ i, f A i * g B i)) :
    score f g + k/18 ≤ log ((Fintype.card ι : ℝ) + 1) := by
  induction k with
  | zero =>
    simp only [score, roll, Nat.cast_zero, zero_div, add_zero]
    exact subcap _ (fun i => mul_nonneg (hf _ i) (hg _ i)) ((mass _ _).1 (by simp [hits])).2
  | succ k ih =>
    have nn (u : Mask (k+1) → ι → ℝ) (h : ∀ A i, 0 ≤ u A i) :
        ∀ A i, 0 ≤ avg u A i :=
      fun _ _ => div_nonneg (add_nonneg (h _ _) (h _ _)) (by norm_num)
    have left := ih (avg f) (fix false g) (nn _ hf) (fun _ _ => hg _ _) (by
      intro A B
      simp only [avg, blend, fix, div_mul_eq_mul_div, add_mul, Finset.sum_add_distrib]
      rw [show ∀ f : ι → ℝ, (∑ i, f i / 2) = (∑ i, f i) / 2 by
        intro f; simp only [div_eq_mul_inv, Finset.sum_mul], Finset.sum_add_distrib]
      apply okhalf
      · simpa [step] using mass (Fin.cons false A) (Fin.cons false B)
      simpa [step] using mass (Fin.cons true A) (Fin.cons false B))
    have right := ih (fix false f) (avg g) (fun _ _ => hf _ _) (nn _ hg) (by
      intro A B
      simp only [avg, blend, fix, ← mul_div_assoc, mul_add, Finset.sum_add_distrib]
      rw [show ∀ f : ι → ℝ, (∑ i, f i / 2) = (∑ i, f i) / 2 by
        intro f; simp only [div_eq_mul_inv, Finset.sum_mul], Finset.sum_add_distrib]
      apply okhalf
      · simpa [step] using mass (Fin.cons false A) (Fin.cons false B)
      simpa [step] using mass (Fin.cons false A) (Fin.cons true B))
    have gain : score f g + 1/18 ≤
        (score (avg f) (fix false g) + score (fix false f) (avg g))/2 := by
      unfold score
      rw [roll]
      apply roll_le
      intro A B d
      let p (u v : Bool) := fun i => f (Fin.cons u A) i * g (Fin.cons v B) i
      have pos (u v : Bool) (i : ι) : 0 ≤ p u v i := mul_nonneg (hf _ _) (hg _ _)
      have h := increment (pos false false) (pos true false) (pos false true) (pos true true)
        (fun i => by unfold p; ring)
        (((mass _ _).1 (by simp [step, d])).2)
        (((mass _ _).1 (by simp [step, d])).1)
        (((mass _ _).1 (by simp [step, d])).1)
        ((mass _ _).2 (by simp [step, d]))
      simpa only [avg, fix, blend, p, div_mul_eq_mul_div, ← mul_div_assoc, mul_add, add_mul] using h
    rw [Nat.cast_succ]
    linarith only [gain, left, right]

theorem width (f g : Mask k → ι → ℝ) (hf : ∀ A i, 0 ≤ f A i) (hg : ∀ B i, 0 ≤ g B i)
    (mass : ∀ A B, ok (hits A B) (∑ i, f A i * g B i)) :
    (k : ℝ)/18 ≤ log ((Fintype.card ι : ℝ) + 1) := by
  have hn : 0 ≤ score f g := by
    apply roll_nonneg
    intro A B h
    have nn (i : ι) := mul_nonneg (hf A i) (hg B i)
    apply Finset.sum_nonneg
    intro i hi
    have le : f A i * g B i ≤ 1 :=
      (Finset.single_le_sum (f := fun j => f A j * g B j) (fun j _ => nn j) hi).trans
        (((mass A B).1 h).2)
    exact neg_nonneg.mpr (mul_nonpos_of_nonneg_of_nonpos (nn i) (log_nonpos (nn i) le))
  linarith only [hn, potential f g hf hg mass]

#print axioms width

end
end LiftChanges
end DisjointCheck
