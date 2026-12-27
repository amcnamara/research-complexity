import Std

/-!
One-sign Boolean tables after a possible global output flip.
The two wires can even have different tables, including precomposed local maps.
-/

namespace LiftProducts
variable {X Y : Type}

/-- Three corners equal to one force the fourth to be one. -/
def Closed (g : X → Y → Bool) : Prop :=
  ∀ a b c d, g a c = true → g a d = true → g b c = true → g b d = true

theorem sameColumn (g : X → Y → Bool) (hg : Closed g) (x : X) (c d : Y)
    (hx : g x c = true) (hx' : g x d = true) :
    (∀ u, g u c = g u d) := by
  intro u
  have h := hg x u c d hx hx'
  have k := hg x u d c hx' hx
  cases h1 : g u c <;> cases h2 : g u d <;> simp [h1,h2] at h k ⊢

private theorem flipBits (a b c d : Bool)
    (h : (a ^^ b) = true) (hp : (c ^^ d) = true)
    (h1 : a = true → c = true → False) (h2 : b = true → d = true → False) :
    (a ^^ true) = c ∧ (!(a ^^ true)) = d := by
  cases a <;> cases b <;> cases c <;> cases d <;> simp_all

private theorem keepBits (a b c d : Bool)
    (h : (a ^^ b) = true) (hp : (c ^^ d) = true) (hs : a = c ∨ b = d) :
    (a ^^ false) = c ∧ (!(a ^^ false)) = d := by
  cases a <;> cases b <;> cases c <;> cases d <;> simp_all

/-- Passing pairs at a charged degree-two vertex admit a separated repair. -/
theorem repairSigns (f g : X → Y → Bool) (hf : Closed f) (hg : Closed g)
    (y₀ : Y) (pass : ∀ x, (f x y₀ ^^ g x y₀) = true) :
    ∃ (u : X → Bool) (v : Y → Bool), ∀ x y, (f x y ^^ g x y) = true →
      (u x ^^ v y) = f x y ∧ (!(u x ^^ v y)) = g x y := by
  classical
  let keep (y : Y) := (∀ i, f i y₀ = f i y) ∨ (∀ i, g i y₀ = g i y)
  refine ⟨(fun x => f x y₀), (fun y => if keep y then false else true), ?_⟩
  intro x y hp
  by_cases h : keep y
  · simp only [if_pos h]
    apply keepBits _ _ _ _ (pass x) hp
    exact Or.imp (fun eq => eq x) (fun eq => eq x) h
  · simp only [if_neg h]
    apply flipBits _ _ _ _ (pass x) hp
    · exact fun hx hy => h (.inl (sameColumn f hf x y₀ y hx hy))
    · exact fun hx hy => h (.inr (sameColumn g hg x y₀ y hx hy))

/-- No odd two-by-two restriction gives separated XOR on a nonempty table. -/
theorem separated (g : X → Y → Bool) (x₀ : X) (y₀ : Y)
    (even : ∀ x y, (g x y ^^ g x y₀ ^^ g x₀ y ^^ g x₀ y₀) = false) :
    ∃ (u : X → Bool) (v : Y → Bool), ∀ x y, (u x ^^ v y) = g x y := by
  refine ⟨fun x => g x y₀, fun y => g x₀ y ^^ g x₀ y₀, ?_⟩
  intro x y
  have h := even x y
  change (g x y₀ ^^ (g x₀ y ^^ g x₀ y₀)) = g x y
  generalize g x y = a, g x y₀ = b, g x₀ y = c, g x₀ y₀ = d at h ⊢
  cases a <;> cases b <;> cases c <;> cases d <;> simp at h ⊢

#print axioms sameColumn
#print axioms repairSigns
#print axioms separated
end LiftProducts
