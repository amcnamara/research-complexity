import Std

/- The observation at a node is the restriction of a fixed matching to an
edge set. A transcript stores only the union of positive answers. -/
namespace HallRecord

variable {E W : Type}

inductive Decoder (E W : Type) where
  | leaf (w : W)
  | ask (q : E → Bool) (next : (E → Bool) → Decoder E W)

def evaluate : Decoder E W → (E → Bool) → W × (E → Bool)
  | .leaf w, _ => (w, fun _ => false)
  | .ask q next, M =>
    let a := fun e => q e && M e
    let r := evaluate (next a) M
    (r.1, fun e => a e || r.2 e)

def sub (a b : E → Bool) : Prop := ∀ e, a e = true → b e = true

theorem recordsUsed (T : Decoder E W) (M : E → Bool) :
    sub (evaluate T M).2 M := by
  induction T with
  | leaf w => simp [sub, evaluate]
  | ask q next ih =>
    intro e he
    change ((q e && M e) || (evaluate (next fun f => q f && M f) M).2 e) = true at he
    rcases Bool.or_eq_true_iff.mp he with h | h
    · exact (Bool.and_eq_true_iff.mp h).2
    · exact ih _ e h

theorem sandwich (T : Decoder E W) (M N : E → Bool)
    (lo : sub (evaluate T M).2 N) (hi : sub N M) :
    evaluate T N = evaluate T M := by
  induction T with
  | leaf w => rfl
  | ask q next ih =>
    have h : (fun e => q e && N e) = (fun e => q e && M e) := by
      funext e
      cases hq : q e with
      | false => simp
      | true =>
        simp only [Bool.true_and]
        cases hm : M e with
        | false =>
          cases hn : N e with
          | false => rfl
          | true => exact False.elim (by have := hi e hn; simp [hm] at this)
        | true => exact lo e (by simp [evaluate, hq, hm])
    have tail := ih (fun e => q e && M e)
      (by intro e he; exact lo e (by simp [evaluate, he]))
    simp only [evaluate]
    rw [h, tail]
    refine Prod.ext rfl ?_
    funext e
    exact congrArg (fun b => b || (evaluate (next fun f => q f && M f) M).2 e)
      (congrFun h e)

theorem replay (T : Decoder E W) (M : E → Bool) :
    evaluate T (evaluate T M).2 = evaluate T M :=
  sandwich T _ _ (fun _ h => h) (recordsUsed T M)

theorem injective (T : Decoder E W) (M : W → E → Bool)
    (leafCorrect : ∀ w, (evaluate T (M w)).1 = w)
    {v w : W} (eq : (evaluate T (M v)).2 = (evaluate T (M w)).2) : v = w := by
  calc
    v = (evaluate T (M v)).1 := (leafCorrect v).symm
    _ = (evaluate T (evaluate T (M v)).2).1 := by rw [replay]
    _ = (evaluate T (evaluate T (M w)).2).1 := by rw [eq]
    _ = (evaluate T (M w)).1 := by rw [replay]
    _ = w := leafCorrect w

#print axioms recordsUsed
#print axioms sandwich
#print axioms replay
#print axioms injective
end HallRecord
