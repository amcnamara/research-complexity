import Cores

namespace CoreCounts
variable {X : Type} [DecidableEq X]

def through (s : List X) (g : Family X) : Family X := g.filter (includes s)
def deg (s : List X) (g : Family X) := (through s g).length
def rest (s e : List X) := e.filter fun x => !decide (x ∈ s)
def link (s : List X) (g : Family X) := (through s g).map (rest s)

theorem link_size (s : List X) (g : Family X) : (link s g).length = deg s g := by
  simp [link, deg]

theorem outside (r : Word X) (s e : List X) :
    full r (rest s e) = e.all (fun y => decide (y ∈ s) || r y) := by
  apply Bool.eq_iff_iff.mpr
  simp only [full, rest, List.all_eq_true, List.mem_filter, Bool.not_eq_true',
    decide_eq_false_iff_not, Bool.or_eq_true, decide_eq_true_eq]
  constructor
  · intro h y hy
    by_cases hs : y ∈ s
    · exact Or.inl hs
    exact Or.inr (h y ⟨hy, hs⟩)
  · intro h y hy
    exact (h y hy.1).resolve_left hy.2

theorem link_count (r : Word X) (s : List X) (g : Family X) :
    cnt r (link s g) = paid r s g := by
  unfold cnt link through paid
  rw [List.filter_map, List.length_map, List.filter_filter]
  have eq : (fun e => (full r ∘ rest s) e && includes s e) =
            (fun e => includes s e && e.all (fun y => decide (y ∈ s) || r y)) := by
    funext e
    rw [Function.comp_apply, outside, Bool.and_comm]
  rw [eq]

theorem link_degree (s : List X) (v : X) (g : Family X) :
    deg [v] (link s g) = if v ∈ s then 0 else deg (v :: s) g := by
  unfold deg link through
  rw [List.filter_map, List.length_map, List.filter_filter]
  by_cases mem : v ∈ s
  · have eq : (fun e => (includes [v] ∘ rest s) e && includes s e) = (fun _ => false) := by
      funext e
      simp [includes, rest, List.mem_filter, mem]
    rw [eq, if_pos mem]
    simp
  have eq : (fun e => (includes [v] ∘ rest s) e && includes s e) = includes (v :: s) := by
    funext e
    simp [includes, rest, List.mem_filter, mem]
  rw [eq, if_neg mem]

/-- No extension of a selected core satisfies the degree inequality.
    At maximum allowed core size this premise follows from simplicity
    and the edge count cutoff. -/
theorem diffuse (D : Nat) (s : List X) (g : Family X)
    (heavy : g.length < D ^ s.length * deg s g)
    (maximal : ∀ v ∉ s, D ^ (s.length+1) * deg (v :: s) g ≤ g.length)
    (v : X) : D * deg [v] (link s g) < (link s g).length := by
  rw [link_degree, link_size]
  by_cases mem : v ∈ s
  · rw [if_pos mem, Nat.mul_zero]
    exact Nat.pos_of_mul_pos_left (Nat.lt_of_le_of_lt (Nat.zero_le _) heavy)
  rw [if_neg mem]
  have small := Nat.lt_of_le_of_lt (maximal v mem) heavy
  rw [Nat.pow_succ, Nat.mul_assoc] at small
  exact Nat.lt_of_mul_lt_mul_left small

#print axioms link_size
#print axioms link_count
#print axioms link_degree
#print axioms diffuse
end CoreCounts
