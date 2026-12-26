import Mixed

/-! Initial small words are charged once across the full family before
revealing the target. All other events are bounded conditionally. -/
namespace NameBits
open Module Finset Mobile
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {t H r d n : ℕ} {W : Type} [Fintype W]

def shiftRule (u : View t) : Rule t (Tag t) := fun v i c => rule t v i (u i+c)

theorem tail_mass (radius : 3 ≤ H) (tree : View t → Mixed t n r d) :
    mass (fun x : Instance t =>
      result (tree x.2) x.1 ∉ ball t H ∧
        good (eraseSite t) (rule t) x (result (tree x.2) x.1)) ≤
      charge (ball t H).card n 0 * (3/4)^(t-r-d/(H-2)) * Fintype.card (Instance t) := by
  let F (u : View t) (x : Blocks t) := result (tree u) x ∉ ball t H ∧
    good (eraseSite t) (rule t) (x,u) (result (tree u) x)
  have step (u : View t) :
      mass (F u) ≤ charge (ball t H).card n 0 * (3/4)^(t-r-d/(H-2)) *
        Fintype.card (Blocks t) := by
    have stable : fixed (t := t) ⊥ ∅ (fun _ => ∅) (fun _ => True) := fun _ _ _ _ => Iff.rfl
    have miss (v : Tag t) (i) : ∃ c, ¬ shiftRule u v i c := by
      obtain ⟨c,no⟩ := rejects_pair v i
      exact ⟨c-u i,by simpa [shiftRule] using no⟩
    have b := mixed_tree radius miss (tree u) stable (r := r) (d := d) (h := 0)
      (by simp) (by simp) (by simp)
    rw [count_full] at b
    refine le_trans (mono ?_) b
    rintro x ⟨out,good⟩
    refine ⟨trivial,?_,good⟩
    rintro ⟨z,hz,mem⟩
    have eq : z = 0 := hz
    exact out (by simpa [eq] using mem)
  have p := sum_le_card_nsmul univ (fun u => mass (F u)) _ (fun u _ => step u)
  rw [card_univ,nsmul_eq_mul] at p
  have eq : mass (fun x : Instance t => F x.2 x.1) = ∑ u, mass (F u) := by
    unfold mass
    rw [Fintype.sum_prod_type,sum_comm]
  rw [← eq] at p
  refine p.trans ?_
  rw [Fintype.card_prod,Nat.cast_mul]
  exact le_of_eq (by ring)

/-- Finite inequality for the mixed decoder cover. Count the initial
residual among n observations. Cells can use all target bits for free. -/
theorem mixed_cover (radius : 3 ≤ H) (tree : W → View t → Mixed t n r d)
    (all : ∀ x : Instance t, ∃ w, good (eraseSite t) (rule t) x (result (tree w x.2) x.1)) :
    1 ≤ (ball t H).card * (3/4:ℝ)^t + Fintype.card W *
      ((((2:ℝ)^n-1) * (ball t H).card + 1) * (3/4)^(t-r-d/(H-2))) := by
  let I := ball t H
  let B (v : I) (x : Instance t) := good (eraseSite t) (rule t) x v
  let C (w : W) (x : Instance t) := result (tree w x.2) x.1 ∉ I ∧
    good (eraseSite t) (rule t) x (result (tree w x.2) x.1)
  have split : mass (fun _ : Instance t => True) ≤
      mass (fun x => ∃ v, B v x) + mass (fun x => ∃ w, C w x) := by
    apply mass_two
    intro x _
    obtain ⟨w,g⟩ := all x
    by_cases e : result (tree w x.2) x.1 ∈ I
    · exact Or.inl ⟨⟨_,e⟩,g⟩
    exact Or.inr ⟨w,e,g⟩
  let N : ℝ := Fintype.card (Instance t)
  have left : mass (fun x => ∃ v, B v x) ≤ I.card * ((3/4)^t * N) := by
    have b := sum_le_card_nsmul (univ : Finset I) (fun v => mass (B v))
      ((3/4)^t*N) (fun v _ => initial (eraseSite t) rejects_pair v)
    rw [card_univ,Fintype.card_coe,nsmul_eq_mul] at b
    exact (mass_union B (fun _ a => a)).trans b
  have right : mass (fun x => ∃ w, C w x) ≤ Fintype.card W *
      ((charge I.card n 0 * (3/4)^(t-r-d/(H-2))) * N) := by
    have b := sum_le_card_nsmul univ (fun w => mass (C w))
      (charge I.card n 0 * (3/4)^(t-r-d/(H-2)) * N)
      (fun w _ => tail_mass radius (tree w))
    rw [card_univ,nsmul_eq_mul] at b
    exact (mass_union C (fun _ a => a)).trans b
  have pos : 0 < N := by unfold N; positivity
  apply le_of_mul_le_mul_right _ pos
  rw [one_mul,add_mul,mul_assoc,mul_assoc (Fintype.card W : ℝ)]
  rw [count_full] at split
  rw [charge_eq,pow_zero,one_mul] at right
  exact split.trans (add_le_add left right)

#print axioms NameBits.mixed_cover
end
end NameBits
