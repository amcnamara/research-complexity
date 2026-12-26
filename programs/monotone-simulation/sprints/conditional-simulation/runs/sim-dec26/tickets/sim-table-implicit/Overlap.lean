import Std.Tactic

namespace ExposureCounts
variable {I : Type}

/- On negative labels only, the enlarged requests in (14) contain
   all the other child's possible negatives that are also available here. -/
theorem intersection (l r dl dr a b : I → Bool)
    (left : ∀ i, l i → dl i) (right : ∀ i, r i → dr i)
    (la : ∀ i, dl i → dr i → a i) (rb : ∀ i, dl i → dr i → b i) :
    (fun i => (l i && a i) && (r i && b i)) = (fun i => l i && r i) := by
  funext i
  cases hl : l i with
  | false => simp
  | true =>
    cases hr : r i with
    | false => simp
    | true => simp [la i (left i hl) (right i hr), rb i (left i hl) (right i hr)]

theorem unionCount (labels : List I) (l r a b : I → Bool)
    (expose : (fun i => (l i && a i) && (r i && b i)) = (fun i => l i && r i)) :
    labels.countP (fun i => l i || r i) =
      labels.countP l + labels.countP r -
      labels.countP (fun i => (l i && a i) && (r i && b i)) := by
  rw [expose]
  have h : labels.countP (fun i => l i || r i) + labels.countP (fun i => l i && r i)
      = labels.countP l + labels.countP r := by
    induction labels with
    | nil => rfl
    | cons i t ih =>
      simp only [List.countP_cons]
      cases hl : l i <;> cases hr : r i <;> simp <;> omega
  omega

/- A proof can choose the word of its positive requirements. Conversely,
   a joint assignment satisfying all selected signs forbids a cross-conflict. -/
theorem proofWord (x pos neg : I → Prop) :
    ((∀ i, pos i → x i) ∧ (∀ i, pos i → ¬neg i)) ↔
    ∃ y : I → Prop, (∀ i, y i → x i) ∧ (∀ i, pos i → y i) ∧ (∀ i, neg i → ¬y i) := by
  constructor
  · rintro ⟨p, ok⟩
    exact ⟨pos, p, fun _ h => h, fun i h z => ok i z h⟩
  · rintro ⟨y, sub, p, n⟩
    exact ⟨fun i h => sub i (p i h), fun i h z => n i z (p i h)⟩

#print axioms intersection
#print axioms unionCount
#print axioms proofWord
end ExposureCounts
