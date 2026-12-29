import Mathlib.Tactic

/- One ordered list of NOT inputs. Arithmetic for varying the comparison
   price and the input-weight interval while retaining that list. -/
namespace LiftThree.PriceWindows

theorem coarsen (x g m : ℕ) : x / g / m = x / (g * m) :=
  Nat.div_div_eq_div_mul x g m

/-- Only the middle segment needs the supplied separator. -/
theorem tails {α : Type*} (score : α → ℕ) (A B F : α → Prop) {u v : ℕ}
    (pos : ∀ x, u ≤ score x → score x ≤ v → A x → F x)
    (neg : ∀ x, u ≤ score x → score x ≤ v → B x → ¬F x) :
    let G := fun x => v < score x ∨ (u ≤ score x ∧ F x)
    (∀ x, u ≤ score x → A x → G x) ∧ (∀ x, score x ≤ v → B x → ¬G x) := by
  constructor
  · intro x h hx
    exact (le_or_gt (score x) v).elim (fun h' => Or.inr ⟨h, pos x h h' hx⟩) Or.inl
  · rintro x h hx (bad | ⟨lo, good⟩)
    · exact (not_lt_of_ge h) bad
    · exact neg x lo h hx good

/-- For a hard pair of tails the endpoint blocks must differ. -/
theorem crossing {α : Type*} (i : α → ℕ) (A B : α → Prop)
    (cheap : (α → Prop) → Prop) {l r : ℕ}
    (bins : ∀ j, ∃ G, cheap G ∧ (∀ x, j ≤ i x → A x → G x) ∧
                                    (∀ x, i x ≤ j → B x → ¬G x))
    (hard : ¬ ∃ G, cheap G ∧ (∀ x, l ≤ i x → A x → G x) ∧
                                (∀ x, i x ≤ r → B x → ¬G x)) : l < r := by
  by_contra! h
  obtain ⟨G, c, a, b⟩ := bins l
  exact hard ⟨G, c, a, fun x hx => b x (hx.trans h)⟩

/-- Each half-open interval must cross a distinct boundary in the
    available range. Its endpoints need not originally be attained. -/
theorem count {α : Type*} (s : Finset α) (l r : α → ℕ) {a w d : ℕ}
    (hd : 0 < d)
    (hits : ∀ i ∈ s, a / d ≤ l i ∧ l i < r i ∧ r i ≤ (a+w)/d)
    (sep : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → r i ≤ l j ∨ r j ≤ l i) :
    s.card ≤ w / d + 1 := by
  have inj : Set.InjOn r ↑s := by
    intro i hi j hj h
    by_contra ne
    have := hits i hi
    have := hits j hj
    rcases sep i hi j hj ne with dij | dji <;> omega
  have sub : s.image r ⊆ Finset.Ioc (a/d) ((a+w)/d) := by
    intro x hx
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨left, gap, right⟩ := hits i hi
    exact Finset.mem_Ioc.mpr ⟨left.trans_lt gap, right⟩
  have ub := Finset.card_le_card sub
  rw [Finset.card_image_of_injOn inj, Nat.card_Ioc] at ub
  have ha := (Nat.div_lt_iff_lt_mul hd).mp (Nat.lt_succ_self (a / d))
  have hw := (Nat.div_lt_iff_lt_mul hd).mp (Nat.lt_succ_self (w / d))
  have step : (a+w)/d < a/d+1+(w/d+1) := by
    apply (Nat.div_lt_iff_lt_mul hd).mpr
    rw [Nat.add_mul]
    exact Nat.add_lt_add ha hw
  exact ub.trans (Nat.sub_le_iff_le_add.mpr (by linarith only [step]))

/-- An extremal comparison on each newly exposed block suffices. -/
theorem descent {n : ℕ} (low high : ℕ → ℕ)
    (gap : ∀ i, i < n → low i < high i)
    (next : ∀ i, i+1 < n → high (i+1) ≤ low i) :
    ∀ i j, i < j → j < n → high j ≤ low i := by
  intro i j hij hj
  induction j with
  | zero => omega
  | succ j ih =>
    have step := next j hj
    by_cases h : i = j
    · exact h.symm ▸ step
    · exact step.trans ((gap j (by omega)).le.trans (ih (by omega) (by omega)))

#print axioms coarsen
#print axioms tails
#print axioms crossing
#print axioms count
#print axioms descent

end LiftThree.PriceWindows
