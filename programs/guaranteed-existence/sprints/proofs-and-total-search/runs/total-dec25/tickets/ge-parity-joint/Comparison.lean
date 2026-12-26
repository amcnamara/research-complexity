import Joint
import ExtraGraph

/-! The very same mixed decoder also has a stable completed transcript.
Combine this with the per-answer decomposition and the disjoint count. -/
namespace Joint
open Residual Pointers Extra Agreement Decoding GroupsBound Finset
open scoped Classical
noncomputable section
variable {V : Type} {t q n r a b : ℕ}

def traceAt : {n r : ℕ} → Mixed t n r → Input t → Group t × Queries t n
  | _, _, .leaf _, _ => (∅,Fin.elim0)
  | _, _, .ask z branch, x =>
    let p := traceAt (branch (readAt x z)) x
    (p.1,Fin.cons (α := fun _ => Tag t) z p.2)
  | _, _, .probe i branch, x =>
    let p := traceAt (branch (x.2 i)) x
    (insert i p.1,p.2)

theorem trace_agrees (tr : Mixed t n r) (x : Input t) :
    (traceAt tr x).1.card ≤ r ∧
    ∀ y, (∀ j, readAt x ((traceAt tr x).2 j) = readAt y ((traceAt tr x).2 j)) →
      Rows (traceAt tr x).1 x y → traceAt tr y = traceAt tr x ∧ evaluate tr y = evaluate tr x := by
  induction tr with
  | leaf => simp [traceAt,evaluate]
  | @probe n r i branch ih =>
    simp only [traceAt,evaluate]
    refine ⟨(card_insert_le _ _).trans (Nat.succ_le_succ (ih (x.2 i)).1),?_⟩
    intro y views rows
    obtain ⟨st,eq⟩ := (ih (x.2 i)).2 y views (fun j hj => rows j (mem_insert_of_mem hj))
    rw [← rows i (mem_insert_self ..),st,eq]
    exact ⟨rfl,rfl⟩
  | @ask n r z branch ih =>
    simp only [traceAt,evaluate]
    refine ⟨(ih (readAt x z)).1,?_⟩
    intro y views rows
    have e : readAt x z = readAt y z := by simpa only [Fin.cons_zero] using views 0
    obtain ⟨st,eq⟩ := (ih (readAt x z)).2 y
      (fun j => by simpa only [Fin.cons_succ] using views j.succ) rows
    rw [← e,st,eq]
    exact ⟨rfl,rfl⟩

theorem stable_tree (tag : V → Tag t) (choose : V → View t → Mixed t n r) :
    BudgetExtra tag r (fun v x => evaluate (choose v (readAt x (tag v))) x)
      (fun v x => (traceAt (choose v (readAt x (tag v))) x).1)
      (fun v x => (traceAt (choose v (readAt x (tag v))) x).2) := by
  intro v x
  obtain ⟨size,h⟩ := trace_agrees (choose v (readAt x (tag v))) x
  refine ⟨size,?_⟩
  intro y hv views rows
  obtain ⟨st,eq⟩ := h y views rows
  simp only [← hv,st,eq,and_self]

variable [Fintype V] {tag : V → Tag t} {f p : Pointer V t} {ans : Answer V t}
    {R T K : Log V t} {D : Choices V t n}
variable (hf : Budget tag q f R) (hp : Budget tag q p T) (ha : BudgetExtra tag r ans K D)
include hf hp ha

theorem sliced {G : List (Group t)} (split : SplitRows (a+(n+1)) G)
    (len : G.length = b+(2^(n+1)-1)) (cost : 2*q+r < a*b) (v : V) (d : Tag t)
    (valid : ∀ x, flow f p x v ≠ 0 → Valid x (ans v x)) :
    ∑ x, weight H G univ 1 x * part f p ans v d x = 0 := by
  refine grouped_general (w := tag v) (u := d) split len cost
    (termAt f p ans R T K D v d) _ ?_ ?_ ?_
  · rintro ⟨u,c,S,W⟩
    by_cases hs : S.card ≤ 2*q+r
    · exact ⟨tag u :: List.ofFn W,S,by simp,hs,term_reads hf hp ha v u d c S W⟩
    refine ⟨tag u :: List.ofFn W,∅,by simp,by simp,?_⟩
    intro x y _ _ _
    have ne (x : Input t) : rows R T K v u c x ≠ S :=
      fun e => hs (e ▸ log_bound hf hp ha v u c x)
    simp [termAt,ne]
  · intro x
    simp only [Extra.Index,Fintype.sum_prod_type,part,flow,mul_sum]
    simp [termAt,ite_and]
  · intro x hx
    by_cases e : ans v x = d
    · rw [← e]
      apply valid
      intro he
      simp [part,he] at hx
    simp [part,e] at hx

variable (root : V) (source : ∀ x, flow f p x root = -1)
include source

theorem stable_bound (correct : ∀ x v, v ≠ root → flow f p x v ≠ 0 → Valid x (ans v x))
    (cost : 2*q+r < a*b) : t < (a+(n+2))*(b+(2^(n+1)-1)) := by
  by_contra! tooMany
  obtain ⟨G,len,split,_⟩ := allocate (a+(n+1)) (b+(2^(n+1)-1)) (univ : Group t)
    (by rw [card_univ,Fintype.card_fin,Nat.mul_comm]; exact tooMany)
  have hz : ∑ x, ∑ v ∈ univ.erase root, ∑ d,
      weight H G univ 1 x * part f p ans v d x = 0 := by
    rw [sum_comm]
    apply sum_eq_zero
    intro v hv
    have ne := (mem_erase.mp hv).1
    rw [sum_comm]
    exact sum_eq_zero fun d _ => sliced hf hp ha split len cost v d
      (fun x => correct x v ne)
  have bal (x : Input t) := balance_answers f p ans root x (source x)
  simp_rw [← mul_sum,bal,mul_one] at hz
  exact nonzero_mass split univ 1 (by decide) hz

omit ha in
theorem row_comparison (choose : V → View t → Mixed t n r)
    (correct : ∀ v x, v ≠ root → flow f p x v ≠ 0 →
      Valid x (evaluate (choose v (readAt x (tag v))) x))
    (cost : 2*q+r < a*b) : t < (a+(n+2))*(b+(2^(n+1)-1)) :=
  stable_bound hf hp (stable_tree tag choose) root source (fun x v => correct v x) cost

#print axioms Joint.stable_tree
#print axioms Joint.stable_bound
#print axioms Joint.row_comparison
end
end Joint
