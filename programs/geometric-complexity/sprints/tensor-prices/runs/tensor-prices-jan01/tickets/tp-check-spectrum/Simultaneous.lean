import Averages
import Mathlib.Analysis.Subadditive
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.GeomSum

/- In a compact convex family stable under normalized translation,
   realize the largest power rate at a given target by one function
   which is multiplicative everywhere. The index monoid has no zero. -/
open Finset Filter
namespace SpectralAverage

variable {S : Type*} [CommMonoid S] {K : Set (S → ℝ)}

structure Family (K : Set (S → ℝ)) : Prop where
  inhabited : K.Nonempty
  compact : IsCompact K
  cvx : Convex ℝ K
  unit : ∀ h ∈ K, h 1 = 1
  lower : ∀ h ∈ K, ∀ z, 1 ≤ h z
  stable : ∀ h ∈ K, ∀ x, (fun z => h (x*z) / h x) ∈ K

def fiber (K : Set (S → ℝ)) (y : S) (r : ℝ) :=
  K ∩ ⋂ z : S, {h : S → ℝ | h (y*z) = r*h z}

theorem fiberMem {y : S} {r : ℝ} {h : S → ℝ} :
    h ∈ fiber K y r ↔ h ∈ K ∧ ∀ z, h (y*z) = r*h z := by
  simp [fiber]

theorem restrict (F : Family K) (y : S) (r : ℝ)
    (ne : ∃ h ∈ K, ∀ z, h (y*z) = r*h z) : Family (fiber K y r) := by
  obtain ⟨h, hh, he⟩ := ne
  refine ⟨⟨h,fiberMem.mpr ⟨hh,he⟩⟩, F.compact.inter_right ?_, ?_,
    fun g hg => F.unit g hg.1, fun g hg => F.lower g hg.1, ?_⟩
  · exact isClosed_iInter (fun z => isClosed_eq (continuous_apply _)
      (continuous_const.mul (continuous_apply _)))
  · intro u hu v hv a b ha hb hab
    refine fiberMem.mpr ⟨F.cvx hu.1 hv.1 ha hb hab,fun z => ?_⟩
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul,
      (fiberMem.mp hu).2 z, (fiberMem.mp hv).2 z]
    ring
  · intro g hg x
    refine fiberMem.mpr ⟨F.stable _ hg.1 x, fun z => ?_⟩
    rw [mul_left_comm x y z, (fiberMem.mp hg).2, mul_div_assoc]

/-- Solve one more equation while preserving every condition defining K.
    The final inequality expresses optimality at this target in exponential rate. -/
theorem impose (F : Family K) (y : S) :
    ∃ r : ℝ, Family (fiber K y r) ∧
      ∀ t : ℝ, 1 < t → ∃ N : ℕ, ∀ n ≥ N, ∀ h ∈ K, h (y^n) ≤ (r*t)^n := by
  classical
  choose f mem best using fun z : S =>
    F.compact.exists_isMaxOn F.inhabited (continuous_apply z).continuousOn
  let G (z : S) := f z z
  have upper (h) (hh : h ∈ K) (z) : h z ≤ G z := best z hh
  have one (z) : 1 ≤ G z := F.lower _ (mem z) _
  have gp (z) : 0 < G z := zero_lt_one.trans_le (one z)
  have submul (x z : S) : G (x*z) ≤ G x * G z := by
    let h := f (x*z)
    have hh : h ∈ K := mem _
    have hp := zero_lt_one.trans_le (F.lower h hh x)
    have ub : h (x*z) / h x ≤ G z := upper _ (F.stable h hh x) _
    apply ((div_le_iff₀ hp).mp ub).trans
    rw [mul_comm]
    exact mul_le_mul_of_nonneg_right (upper h hh x) (gp _).le
  let u (n : ℕ) := Real.log (G (y^n))
  have sub : Subadditive u := by
    intro m n
    unfold u
    rw [pow_add, ← Real.log_mul (gp _).ne' (gp _).ne']
    exact Real.log_le_log (gp _) (submul _ _)
  have bdd : BddBelow (Set.range fun n : ℕ => u n / (n : ℝ)) := by
    refine ⟨0, ?_⟩
    rintro _ ⟨n,rfl⟩
    exact div_nonneg (Real.log_nonneg (one _)) (Nat.cast_nonneg n)
  let r := Real.exp sub.lim
  have rp : 0 < r := Real.exp_pos _
  have peak (n : ℕ) : ∃ h ∈ K, r^n ≤ h (y^n) := by
    refine ⟨_,mem (y^n),?_⟩
    change r^n ≤ G (y^n)
    by_cases hn : n = 0
    · simpa [hn] using one (1 : S)
    have hp : 0 < (n : ℝ) := by exact_mod_cast Nat.pos_of_ne_zero hn
    unfold r
    rw [← Real.exp_nat_mul, ← Real.le_log_iff_exp_le (gp _), mul_comm]
    exact (le_div_iff₀ hp).mp (sub.lim_le_div bdd hn)
  have tail (t : ℝ) (ht : 1 < t) :
      ∃ N : ℕ, ∀ n ≥ N, ∀ h ∈ K, h (y^n) ≤ (r*t)^n := by
    have tp : 0 < t := zero_lt_one.trans ht
    have gt : sub.lim < sub.lim + Real.log t := lt_add_of_pos_right _ (Real.log_pos ht)
    obtain ⟨N, hN⟩ := eventually_atTop.1 ((sub.tendsto_lim bdd).eventually_lt_const gt)
    refine ⟨N+1, fun n hn h hh => (upper h hh _).trans ?_⟩
    have np : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
    rw [← Real.log_le_log_iff (gp _) (pow_pos (mul_pos rp tp) _),
      Real.log_pow, Real.log_mul rp.ne' tp.ne', mul_comm]
    unfold r
    rw [Real.log_exp]
    exact ((div_lt_iff₀ np).mp (hN n (by omega))).le
  refine ⟨r,restrict F y r ?_,tail⟩
  refine eigen F.compact F.cvx (fun h hh z => zero_lt_one.trans_le (F.lower h hh z))
    G (fun z => (gp z).le) upper F.stable y rp peak ?_
  intro t ht
  obtain ⟨N, hN⟩ := tail t ht
  let C := 1 + ∑ j ∈ range N, weight y r G j
  have pos (k : ℕ) : 0 ≤ weight y r G k := div_nonneg (gp _).le (pow_pos rp _).le
  have co : 1 ≤ C := le_add_of_nonneg_right (sum_nonneg fun k _ => pos k)
  have cp := zero_lt_one.trans_le co
  refine ⟨C / (t-1),fun n h hh => ?_⟩
  calc
    _ ≤ ∑ j ∈ range n, C*t^j := by
      apply sum_le_sum
      intro j _
      have tp := one_le_pow₀ ht.le (n := j)
      by_cases early : j < N
      · have small : weight y r G j ≤ ∑ i ∈ range N, weight y r G i :=
          single_le_sum (fun k _ => pos k) (mem_range.mpr early)
        have bound : weight y r h j ≤ weight y r G j :=
          div_le_div_of_nonneg_right (upper h hh _) (pow_pos rp _).le
        exact (bound.trans (small.trans (le_add_of_nonneg_left zero_le_one))).trans
          (le_mul_of_one_le_right cp.le tp)
      · apply le_trans _ (le_mul_of_one_le_left (zero_le_one.trans tp) co)
        unfold weight
        rw [div_le_iff₀ (pow_pos rp j), mul_comm, ← mul_pow]
        exact hN j (le_of_not_gt early) h hh
    _ = C * ((t^n-1)/(t-1)) := by rw [← mul_sum, geom_sum_eq ht.ne']
    _ ≤ C * (t^n/(t-1)) := by
      apply mul_le_mul_of_nonneg_left _ cp.le
      exact div_le_div_of_nonneg_right (sub_le_self _ zero_le_one) (sub_nonneg.mpr ht.le)
    _ = _ := by ring

theorem allProducts (F : Family K) :
    ∃ h ∈ K, ∀ x z, h (x*z) = h x*h z := by
  classical
  let D (x : S) : Set (S → ℝ) := ⋂ z, {h | h (x*z) = h x*h z}
  have cl (x) : IsClosed (D x) :=
    isClosed_iInter fun z => isClosed_eq (continuous_apply _)
      ((continuous_apply x).mul (continuous_apply z))
  have lists (s : Finset S) :
      ∃ J, Family J ∧ J ⊆ K ∧ ∀ h ∈ J, ∀ x ∈ s, h ∈ D x := by
    induction s using Finset.induction_on with
    | empty => exact ⟨K,F,Set.Subset.rfl,by simp⟩
    | @insert x s _ ih =>
      obtain ⟨J,G,sub,ok⟩ := ih
      obtain ⟨r,G',_⟩ := impose G x
      refine ⟨fiber J x r,G',fun h hh => sub hh.1,?_⟩
      intro h hh a ha
      rcases mem_insert.mp ha with rfl | ha
      · have eqn := (fiberMem.mp hh).2
        have val : h a = r := by simpa [G.unit _ hh.1] using eqn 1
        apply Set.mem_iInter.mpr
        intro z
        exact (eqn z).trans (congrArg (fun b => b*h z) val.symm)
      · exact ok h hh.1 a ha
  have finite (s : Finset S) : (K ∩ ⋂ x ∈ s, D x).Nonempty := by
    obtain ⟨J,G,sub,ok⟩ := lists s
    obtain ⟨h,hh⟩ := G.inhabited
    exact ⟨h,sub hh,Set.mem_iInter.mpr fun x => Set.mem_iInter.mpr (ok h hh x)⟩
  obtain ⟨h,hh,all⟩ := F.compact.inter_iInter_nonempty D cl finite
  exact ⟨h,hh,fun x z => Set.mem_iInter.mp (Set.mem_iInter.mp all x) z⟩

/-- A single multiplicative member of K simultaneously has the maximum
    exponential rate at the designated target y. -/
theorem realize (F : Family K) (y : S) :
    ∃ h ∈ K, (∀ x z, h (x*z) = h x*h z) ∧
      ∀ t : ℝ, 1 < t → ∃ N : ℕ, ∀ n ≥ N, ∀ g ∈ K, g (y^n) ≤ (h y*t)^n := by
  obtain ⟨r,G,bound⟩ := impose F y
  obtain ⟨h,hh,mul⟩ := allProducts G
  have val : h y = r := by simpa [G.unit h hh] using (fiberMem.mp hh).2 1
  exact ⟨h, hh.1, mul, by rw [val]; exact bound⟩

#print axioms realize
end SpectralAverage
