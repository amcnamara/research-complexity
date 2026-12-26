import RawNodes

/-! Interleaved raw pair probes, rows, and residuals. A final unqueried
answer needs at most one further test on each path. -/
namespace NameBits
open Module Finset Mobile
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {t H r d h n q b : ℕ}
variable {S : Submodule K (Tag t)} {T : Finset (Fin t)} {Q : Cells t} {A : Blocks t → Prop}

def charge (V : ℕ) : ℕ → ℕ → ℝ
  | 0, _ => 1
  | n+1, h => 2^h * V + charge V n (h+1)

theorem charge_eq (V n h : ℕ) :
    charge V n h = 2^h * ((2:ℝ)^n-1) * V + 1 := by
  induction n generalizing h with
  | zero => simp [charge]
  | succ n ih => rw [charge,ih,pow_succ (2:ℝ) h,pow_succ (2:ℝ) n]; ring

def tailEvent (H : ℕ) (ok : Rule t (Tag t)) (S : Submodule K (Tag t))
    (z : Blocks t → Tag t) (x : Blocks t) :=
  ¬ near S H (z x) ∧ Valid (eraseSite t) ok x (z x)

theorem mixed_tree (radius : 3 ≤ H) {ok : Rule t (Tag t)} (miss : ∀ v i, ∃ c, ¬ ok v i c)
    (tree : Mixed t n q b) (stay : fixed S T Q A) (dim : finrank K S ≤ h)
    (rows : T.card + q ≤ r) (probes : (∑ i, (Q i).card) + b ≤ d) :
    mass (fun x => A x ∧ tailEvent H ok S (result tree) x) ≤
      charge (ball t H).card n h * (3/4)^(t-r-d/(H-2)) * mass A := by
  induction tree generalizing S T Q A h with
  | @leaf n q b v =>
    have ch : 1 ≤ charge (ball t H).card n h := by
      rw [charge_eq]
      have : 0 ≤ (2:ℝ)^n - 1 := sub_nonneg.mpr (one_le_pow₀ (by norm_num))
      exact le_add_of_nonneg_left (by positivity)
    by_cases hv : near S H v
    · have z : 0 ≤ charge (ball t H).card n h := zero_le_one.trans ch
      simpa [mass,bit,tailEvent,result,hv] using
        mul_nonneg (mul_nonneg z (show 0 ≤ (3/4:ℝ)^(t-r-d/(H-2)) by positivity)) (mass_nonneg A)
    simp only [tailEvent,result,hv,not_false_eq_true,true_and]
    refine (distant radius miss stay (r := r) (d := d) (by omega) (by omega) hv).trans ?_
    exact mul_le_mul_of_nonneg_right (le_mul_of_one_le_left (by positivity) ch) (mass_nonneg _)
  | @inspect n q b i j next ih =>
    refine partition_bound A (fun x => x i (unitVec j))
      (fun c => tailEvent H ok S (result (next c))) _ ?_
    intro c
    exact ih c (fix_probe stay i j c) dim rows (by have := addProbe_size Q i j; omega)
  | @row n q b i next ih =>
    letI : Finite (Tag t →ₗ[K] Pair) := Finite.of_injective
      (fun f : Tag t →ₗ[K] Pair => (f : Tag t → Pair)) (fun _ _ e => LinearMap.ext (congrFun e))
    refine @partition_bound (Blocks t) (Tag t →ₗ[K] Pair) (Fintype.ofFinite _) _ A (fun x => x i)
      (fun u => tailEvent H ok S (result (next u))) _ ?_
    intro u
    exact ih u (fix_row stay i u) dim (by have := card_insert_le i T; omega) probes
  | @observe n q b v next ih =>
    let z := result (Mixed.observe v next)
    let B (x) := A x ∧ ¬ near S H (z x) ∧ near (enlarge S v) H (z x) ∧
      Valid (eraseSite t) ok x (z x)
    let C (x) := A x ∧ tailEvent H ok (enlarge S v) z x
    have split : mass (fun x => A x ∧ tailEvent H ok S z x) ≤ mass B + mass C := by
      apply mass_two
      rintro x ⟨hx,old,good⟩
      by_cases hv : near (enlarge S v) H (z x)
      · exact Or.inl ⟨hx,old,hv,good⟩
      exact Or.inr ⟨hx,hv,good⟩
    rw [charge,add_mul,add_mul]
    refine split.trans (add_le_add (new_near radius miss stay (by omega) (by omega) dim v z) ?_)
    refine partition_bound A (reply (eraseSite t) v)
      (fun u => tailEvent H ok (enlarge S v) (result (next u))) _ ?_
    intro u
    exact ih u (fix_residual stay v u) ((dim_le S v).trans (Nat.add_le_add_right dim 1)) rows probes

#print axioms NameBits.mixed_tree
end
end NameBits
