import Mathlib.Tactic

/- Quantifiers of the two controls. Large values represent any
   choices of routed permissions and all padding, not one sample. -/
namespace ResidualControl

theorem common {L R X : Type} (l : L → Prop) (r : R → Prop)
    (hit keep : L → R → X → Prop) (lo hi : X)
    (hitTop : ∀ u v x, hit u v x → hit u v hi)
    (keepBot : ∀ u v x, keep u v lo → keep u v x)
    (noHit : ∀ u v, ¬ l u → ¬ r v → ¬ hit u v hi)
    (passes : ∀ u v, r v → keep u v lo)
    (leftHard : ¬ ∀ u, l u ↔ ∃ v, ¬ r v ∧ hit u v hi)
    (rightHard : ∀ u, ¬ ∀ v, r v ↔ keep u v lo) :
    ∃ u v, l u ∧ ¬ r v ∧ ∀ x, ¬ hit u v x ∧ keep u v x := by
  classical
  have hl : ∃ u, l u ∧ ∀ v, ¬ r v → ¬ hit u v hi := by
    by_contra! h
    apply leftHard
    intro u
    constructor
    · exact h u
    · rintro ⟨v, hv, hx⟩
      exact Classical.byContradiction (fun hu => noHit u v hu hv hx)
  obtain ⟨u, hu, hn⟩ := hl
  have hr : ∃ v, ¬ r v ∧ keep u v lo := by
    by_contra! h
    apply rightHard u
    intro v
    exact ⟨passes u v, fun hk => Classical.byContradiction (fun hv => h v hv hk)⟩
  obtain ⟨v, hv, hk⟩ := hr
  exact ⟨u, v, hu, hv, fun x =>
    ⟨fun hh => hn v hv (hitTop u v x hh), keepBot u v x hk⟩⟩

-- Pairs of independent target equations with one extra output coordinate.
theorem combine (l r f : Prop) :
    (∃ u v : Bool, u ≠ v ∧ (u → r) ∧ (v → l ∧ f)) ↔ r ∨ (l ∧ f) := by
  constructor
  · rintro ⟨u,v,hd,hu,hv⟩
    cases u <;> cases v <;> simp_all
  · rintro (h|h)
    · exact ⟨true,false,by decide, fun _ => h, by simp⟩
    · exact ⟨false,true,by decide, by simp, fun _ => h⟩

-- The same placement and controls are used at every receiver weight.
theorem translate (p w a z base R : ℕ) (hw : 0 < w)
    (span : p ≤ a - base) (fits : a - base ≤ R)
    (pre : base ≤ a) (bound : z ≤ p) :
    let m := a - base - z / w * w
    m ≤ R ∧ a ≤ base + m + z ∧ base + m + z < a + w := by
  have hm := Nat.div_mul_le_self z w
  have ht : z < (z/w+1)*w := (Nat.div_lt_iff_lt_mul hw).mp (by omega)
  rw [Nat.add_mul, Nat.one_mul] at ht
  dsimp
  omega

#print axioms common
#print axioms combine
#print axioms translate
end ResidualControl
