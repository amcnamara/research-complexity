import Std

/- Deterministic descent of matching.md. Words are total functions.
   Lists of queried coordinates can contain duplicates; length overpays.
   Scores are ranks of the finitely many values at each node, on both
   sides together. No arithmetic relation between ranks at different
   gates is used. -/
namespace ScoreWalk

variable {V A : Type}
abbrev Word (V A : Type) := V → A
def agrees (T : List V) (x y : Word V A) := ∀ j ∈ T, x j = y j

structure Rules (V A : Type) (k : Nat) where
  add : A → A → A
  sub : A → A → A
  right : ∀ a b, sub (add a b) a = b
  left : ∀ z a, sub z (sub z a) = a
  recover : ∀ z b, add (sub z b) b = z
  legal : List V → Word V A → Prop
  start : ∀ z, legal [] z
  forget : ∀ {S T z}, legal T z → (∀ j ∈ S, j ∈ T) → legal S z
  extend : ∀ {T z}, legal T z → ∀ (U : List V), (∀ j ∈ T, j ∈ U) →
    U.length ≤ 4*k → ∃ z', agrees T z' z ∧ legal U z'

structure Bounds (V A : Type) where
  high : Word V A → Nat
  low : Word V A → Nat

variable {k : Nat} (G : Rules V A k)

def Good (g : Bounds V A) : Prop :=
  ∃ (T : List V) (a b : Word V A), T.length ≤ 2*k ∧
    G.legal T (fun j => G.add (a j) (b j)) ∧
    ∀ a' b', agrees T a' a → agrees T b' b → g.low b' < g.high a'

/-- For a parent maximizer choose both positive certificates before the
    negative word. Once the parent scores cross, one child crosses and
    supplies its negative certificate. -/
def Step (k : Nat) (g : Bounds V A) (children : Bool → Bounds V A) : Prop :=
  ∀ a, ∃ (scores : Bool → Nat) (U : Bool → List V),
    (∀ i, (U i).length ≤ k ∧
      ∀ a', agrees (U i) a' a → scores i ≤ (children i).high a') ∧
    ∀ b, g.low b < g.high a →
      ∃ (i : Bool) (W : List V), W.length ≤ k ∧
        ∀ b', agrees W b' b → (children i).low b' < scores i

/-- A sufficient input rule. After fixing the first word, an extension
    of the held sum can avoid the one specified edge violation. -/
def Leaf (g : Bounds V A) : Prop :=
  ∀ (T : List V) (z : Word V A), G.legal T z → T.length ≤ 4*k →
    ∀ a, ∃ z', agrees T z' z ∧ g.high a ≤ g.low (fun j => G.sub (z' j) (a j))

theorem descend (g : Bounds V A) (children : Bool → Bounds V A)
    (rule : Step k g children) (hg : Good G g) : ∃ i, Good G (children i) := by
  obtain ⟨T, a, b, small, legal, win⟩ := hg
  obtain ⟨scores, U, hp, hn⟩ := rule a
  let R := T ++ U false ++ U true
  have room : R.length ≤ 4*k := by
    have first := (hp false).1
    have second := (hp true).1
    simp only [R, List.length_append]
    omega
  obtain ⟨z, fixed, ok⟩ := G.extend legal R (fun j h => by simp [R, h]) room
  let b' : Word V A := fun j => G.sub (z j) (a j)
  have hb : agrees T b' b := by
    intro j hj
    exact (congrArg (fun q => G.sub q (a j)) (fixed j hj)).trans (G.right _ _)
  obtain ⟨i, W, len, neg⟩ := hn b' (win a b' (fun _ _ => rfl) hb)
  have sub : ∀ j ∈ U i, j ∈ R := by
    intro j hj
    cases i <;> simp [R, hj]
  have held := G.forget ok sub
  have fits : (U i ++ W).length ≤ 2*k := by
    have := (hp i).1
    rw [List.length_append]
    omega
  obtain ⟨z', old, ok'⟩ := G.extend held (U i ++ W) (fun j h => by simp [h]) (by omega)
  let a' : Word V A := fun j => G.sub (z' j) (b' j)
  refine ⟨i, U i ++ W, a', b', fits, ?_, ?_⟩
  · simp only [a', G.recover]
    exact ok'
  · intro p q hpos hneg
    apply Nat.lt_of_lt_of_le (neg q (fun j hj => hneg j (by simp [hj])))
    apply (hp i).2
    intro j hj
    rw [hpos j (by simp [hj])]
    change G.sub (z' j) (G.sub (z j) (a j)) = _
    rw [old j hj, G.left]

theorem impossibleLeaf (g : Bounds V A) (h : Leaf G g) : ¬ Good G g := by
  rintro ⟨T, a, b, small, held, cross⟩
  obtain ⟨z', same, quiet⟩ := h T _ held (by omega) a
  apply Nat.not_lt_of_ge quiet
  apply cross a _ (fun _ _ => rfl)
  intro j hj
  exact (congrArg (fun q => G.sub q (a j)) (same j hj)).trans (G.right _ _)

theorem noSeparation (g : Nat → Bounds V A) (root : Nat) (w : Word V A)
    (types : ∀ i ≤ root, Leaf G (g i) ∨
      ∃ c : Bool → Nat, (∀ t, c t < i) ∧ Step k (g i) (fun t => g (c t)))
    (all : ∀ a b, (g root).low b < (g root).high a) : False := by
  have none (i : Nat) (h : i ≤ root) : ¬Good G (g i) := by
    induction i using Nat.strongRecOn with
    | ind i ih =>
      intro good
      rcases types i h with leaf | ⟨c, lt, rule⟩
      · exact impossibleLeaf G _ leaf good
      · obtain ⟨t, hg⟩ := descend G _ _ rule good
        exact ih (c t) (lt t) (Nat.le_trans (Nat.le_of_lt (lt t)) h) hg
  exact none root (Nat.le_refl _) ⟨[], w, w, Nat.zero_le _, G.start _, fun a b _ _ => all a b⟩

#print axioms descend
#print axioms impossibleLeaf
#print axioms noSeparation
end ScoreWalk
