import Trade

/-!
Only the disagreements matter. A local guard or summand may read any
set on which all disagreements of this donor pair are in one period.
-/
namespace OrbitTrade
open Finset
open scoped Classical
noncomputable section

variable {I C : Type} {m q L : ℕ}

structure Term (I C : Type) where
  view : Set I
  valid : (I → C) → Prop
  value : (I → C) → ℝ
  localData : ∀ x y, (∀ i ∈ view, x i = y i) → (valid x ↔ valid y) ∧ value x = value y

def branch (s : Finset (Term I C)) : Branch (I → C) where
  guard x := ∀ f ∈ s, f.valid x
  score x := ∑ f ∈ s, f.value x

def mix (r : I → Fin m) (a b : I → C) (u : Fin m → Bool) (i : I) :=
  if u (r i) then b i else a i

theorem recoverMask {r : I → Fin m} {a b : I → C}
    (diff : ∀ j, ∃ i, r i = j ∧ a i ≠ b i) : Function.Injective (mix r a b) := by
  intro u v eq
  funext j
  obtain ⟨i,ri,ne⟩ := diff j
  have h := congrFun eq i
  simp only [mix,ri] at h
  cases eu : u j <;> cases ev : v j <;> simp_all only [Bool.false_eq_true,
    ↓reduceIte,ne,Ne.symm ne]

def confined (r : I → Fin m) (a b : I → C) (s : Set I) :=
  ∃ j, ∀ i ∈ s, a i ≠ b i → r i = j

theorem switch {r : I → Fin m} {a b : I → C} {f : Term I C}
    (fit : confined r a b f.view) (u : Fin m → Bool) (ha : f.valid a) (hb : f.valid b) :
    f.valid (mix r a b u) ∧ f.valid (mix r b a u) ∧
    f.value (mix r a b u) + f.value (mix r b a u) = f.value a + f.value b := by
  obtain ⟨j,hj⟩ := fit
  have l : ∀ i ∈ f.view, mix r a b u i = (if u j then b else a) i := by
    intro i hi
    by_cases same : a i = b i
    · cases h : u j <;> simp [mix,same]
    rw [mix,hj i hi same]
    cases u j <;> rfl
  have rgt : ∀ i ∈ f.view, mix r b a u i = (if u j then a else b) i := by
    intro i hi
    by_cases same : a i = b i
    · cases h : u j <;> simp [mix,same]
    rw [mix,hj i hi same]
    cases u j <;> rfl
  obtain ⟨ok1,eq1⟩ := f.localData _ _ l
  obtain ⟨ok2,eq2⟩ := f.localData _ _ rgt
  rw [ok1,ok2,eq1,eq2]
  cases u j <;> simp [ha,hb,add_comm]

theorem windowTrade {r : I → Fin m} {a b : I → C} {s : Finset (Term I C)}
    (fit : ∀ f ∈ s, confined r a b f.view) (u : Fin m → Bool) :
    preserves (branch s) a b (mix r a b u) (mix r b a u) := by
  intro ha hb
  have block (f : Term I C) (hf : f ∈ s) := switch (fit f hf) u (ha f hf) (hb f hf)
  refine ⟨fun f hf => (block f hf).1,fun f hf => (block f hf).2.1,?_⟩
  simp only [branch,← sum_add_distrib]
  exact sum_congr rfl fun f hf => (block f hf).2.2

theorem commonPeriod {x y T W : ℕ} (pos : 0 < T)
    (late : W ≤ y % T) (near : y ≤ x + W) : y/T ≤ x/T := by
  by_contra! h
  have l := Nat.mul_le_mul_left T (show x/T+1 ≤ y/T from h)
  rw [Nat.mul_add,Nat.mul_one] at l
  have ux := Nat.mod_lt x pos
  have ex := Nat.mod_add_div x T
  have ey := Nat.mod_add_div y T
  omega

variable {Ω : Type} [Fintype Ω]

theorem lowerBound (w : Ω → ℝ) (s : Ω → Fin q → Finset (Term I C))
    (Y : Finset (I → C)) (X : Fin L → I → C) (r : I → Fin m)
    (room : 2*Y.card < 2^m)
    (pos : ∀ o, 0 ≤ w o) (tot : ∑ o, w o = 1) (two : 2 ≤ L)
    (comp : ∀ i, 1/2 ≤ mass w (accepts (fun o b => branch (s o b)) (X i)))
    (diff : ∀ i j, i ≠ j → ∀ k, ∃ t, r t = k ∧ X i t ≠ X j t)
    (fit : ∀ i j, i ≠ j → ∀ o b, ∀ f ∈ s o b, confined r (X i) (X j) f.view) :
    ∃ y, y ∉ Y ∧ (L:ℝ) - 2*q ≤ 2*(L*(L-1:ℝ)) *
        mass w (accepts (fun o b => branch (s o b)) y) := by
  refine forced (J := Fin m → Bool) w _ Y X ?_ pos tot two comp ?_
  · simpa [Fintype.card_fun] using room
  intro i j ne
  exact ⟨mix r (X i) (X j),mix r (X j) (X i),
    recoverMask (diff i j ne),recoverMask (diff j i ne.symm),
    fun u o b => windowTrade (fit i j ne o b) u⟩

end
end OrbitTrade
#print axioms OrbitTrade.recoverMask
#print axioms OrbitTrade.switch
#print axioms OrbitTrade.windowTrade
#print axioms OrbitTrade.commonPeriod
#print axioms OrbitTrade.lowerBound
