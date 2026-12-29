import Std

/- A table consists of the two nonzero colour planes. Bit x + 17*y
   represents (x,y). All direction masks below are for the fixed
   northwest-to-southeast diagonal. No native evaluation is used. -/
namespace Centered

abbrev Patch := Nat × Nat

def tile0 : Patch := (4951816825683431822951710848, 9903595873011465839074869504)
def tile1 : Patch := (65334463679708186280817515261243080835072, 9990750182536870074141190503498397920543113216)
def tile2 : Patch := (1942772642390002383177882257245525885380383357603165189531462202840275377772679921664, 971341857255357938103997248086050547990912472391122194775644497278319867445240659968)
def tile3 : Patch := (44897535824128231372089181138767481597264660831141888, 137016823857172559965410024810935318736160161792)

def flag (i : Nat) := (1 : Nat) <<< i
def board := flag 289 - 1
def bottom := flag 17 - 1
def left := board / bottom
def top := bottom <<< 272
def right := left <<< 16
def rim := left ||| right ||| bottom ||| top
def sites := board ^^^ (top ||| right)

/-- Three disjoint values on a counterclockwise list of vertices.
    (a,b,c) are the bit planes of labels (0,1,2). -/
def cyclic (a b c i j k : Nat) : Nat :=
  ((a >>> i) &&& (b >>> j) &&& (c >>> k)) |||
  ((b >>> i) &&& (c >>> j) &&& (a >>> k)) |||
  ((c >>> i) &&& (a >>> j) &&& (b >>> k))

def faces (t : Patch) : Patch :=
  let a := board ^^^ (t.1 ||| t.2)
  (sites &&& cyclic a t.1 t.2 0 1 17,
   sites &&& cyclic a t.1 t.2 18 17 1)

def valid (t : Patch) (u v : Nat) : Prop :=
  (t.1 ||| t.2) ≤ board ∧ t.1 &&& t.2 = 0 ∧
  t.1 &&& rim = flag u ∧ t.2 &&& rim = flag v ∧
  faces t = (flag 92, 0) ∧ faces t.swap = (0, 0)

instance (t : Patch) (u v : Nat) : Decidable (valid t u v) := by
  unfold valid
  infer_instance

set_option maxRecDepth 4096 in
theorem all_four : valid tile0 7 8 ∧ valid tile1 135 152 ∧
    valid tile2 280 279 ∧ valid tile3 136 119 := by
  decide +kernel

/-- Arithmetic of the actual least-coordinate code on both halves. -/
theorem project (N v : Nat) (h : v < 2*N) :
    let x := 48*N + 16*v + 7
    let y := 16*v + 6
    (x - 48*N) / 16 = v ∧ y / 16 = v ∧
    (x ≥ 64*N ↔ v ≥ N) ∧ x + y + 2 ≤ 128*N := by
  dsimp
  omega

#print axioms all_four
#print axioms project
end Centered
